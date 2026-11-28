"""
API Gateway component.

Target design: a separate API gateway routing requests to microservices.
Prototype:     Flask routes in one application (Simplified).

Run with:  python app.py   then open http://127.0.0.1:5000
"""
import traceback

from flask import Flask, jsonify, render_template, request

from smartshelf.pipeline import ForecastPipeline


def create_app(pipeline=None):
    app = Flask(__name__)
    app.config["PIPELINE"] = pipeline or ForecastPipeline()

    def run_pipeline():
        try:
            return app.config["PIPELINE"].run(days=3)
        except Exception:
            traceback.print_exc()  # show the real error in the terminal
            return {"errors": ["The forecast could not be generated. Please try again later."],
                    "rows": []}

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
        result = run_pipeline() if generated else {"rows": [], "errors": []}
        return render_template("forecast.html", page="forecast", generated=generated,
                               rows=result["rows"], errors=result["errors"])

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