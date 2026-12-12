
import traceback

from flask import Flask, jsonify, render_template, request
from demo import run_demo, fallback_rows

from smartshelf.pipeline import ForecastPipeline


def create_app(pipeline=None):
    app = Flask(__name__)
    app.config["PIPELINE"] = pipeline or ForecastPipeline()

    def run_pipeline():
        try:
            return app.config["PIPELINE"].run(days=3)
        except Exception:
            app.logger.exception("AI forecast failed")
            return {"errors": ["The forecast could not be generated. Please try again later."],
                    "rows": [], "source": None, "warnings": None}

    def page (template, name, result):
            return render_template(template, page=name, errors=result["errors"],warning=result.get("warning"), source=result.get("source"))


    @app.route("/")
    def dashboard():
        result = run_pipeline()
        at_risk = [r for r in result["rows"] if r["risk"] == "High"]
        return render_template("dashboard.html", page="dashboard", rows=result["rows"],
                               at_risk=at_risk, errors=result["errors"])

    @app.route("/inventory")
    def inventory():
        result = run_pipeline()
        return render_template("inventory.html", page="inventory",
                               rows=result["rows"], errors=result["errors"])

    @app.route("/forecast")
    def forecast():
        generated = request.args.get("generate") == "1"
        demo = request.args.get("demo", "")

        if generated and demo:
            result = run_demo(demo)
        elif generated:
            result = run_pipeline()
            result.setdefault("source", "AI model")
        else:
            result = {"rows": [], "errors": []}
        return render_template("forecast.html", page= "forecast", generated= generated, rows=result["rows"], errors=result["errors"],
                               warning=result.get("warning",[]),warnings=result.get("warnings", []), source=result.get("source",""))

    @app.route("/demo")
    def demo():
        mode = request.args.get("mode", "")
        result = run_demo(mode) if mode else {"rows": [], "errors": [], "warnings": [], "source": ""}
        return render_template("demo.html", page="demo", mode=mode,
                               rows=result["rows"], errors=result["errors"],
                               warnings=result["warnings"], source=result["source"])
    @app.route("/reorder")
    def reorder():
        result = run_pipeline()
        to_order = [r for r in result["rows"] if r["reorder_quantity"] > 0]
        return render_template("reorder.html", page="reorder",
                               rows=to_order, errors=result["errors"])

    @app.route("/api/forecast")
    def api_forecast():
        result = run_pipeline()
        status = 200 if not result["errors"] else 422
        return jsonify(result), status

    return app


if __name__ == "__main__":
    create_app().run(debug=True)

