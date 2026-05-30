"""Flask web app for the calculator — serves UI and JSON API."""

import math

from flask import Flask, request, jsonify, render_template

from calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    sqrt,
    percentage,
    CalculatorError,
)

app = Flask(__name__)

OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "power": power,
    "sqrt": sqrt,
    "percentage": percentage,
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    """JSON API: { operation, a, b } → { result } or { error }."""
    try:
        data = request.get_json(force=True)
    except Exception:
        return jsonify({"error": "Ugyldig JSON"}), 400

    if not data or "operation" not in data or "a" not in data:
        return jsonify({"error": "Manglende felt: operation, a, b"}), 400

    operation = data["operation"]
    a = data.get("a")
    b = data.get("b", 0)

    if operation not in OPERATIONS:
        return jsonify({"error": f"Ukjent operasjon: {operation}"}), 400

    try:
        a = float(a)
        b = float(b)
    except (ValueError, TypeError):
        return jsonify({"error": "a og b må være tall"}), 400

    if not math.isfinite(a) or not math.isfinite(b):
        return jsonify({"error": "a og b må være gyldige endelige tall"}), 400

    try:
        if operation == "sqrt":
            result = OPERATIONS[operation](a)
        else:
            result = OPERATIONS[operation](a, b)
    except CalculatorError as e:
        return jsonify({"error": str(e)}), 400

    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
