from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(
        {
            "project": "cloud-cicd-demo",
            "message": "Flask API is running",
            "endpoints": ["/health", "/add/<a>/<b>", "/subtract/<a>/<b>",
                          "/multiply/<a>/<b>", "/divide/<a>/<b>"],
        }
    )


@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.get("/add/<int:a>/<int:b>")
def add(a: int, b: int):
    return jsonify({"operation": "add", "a": a, "b": b, "result": a + b})


@app.get("/subtract/<int:a>/<int:b>")
def subtract(a: int, b: int):
    return jsonify({"operation": "subtract", "a": a, "b": b, "result": a - b})


@app.get("/multiply/<int:a>/<int:b>")
def multiply(a: int, b: int):
    return jsonify({"operation": "multiply", "a": a, "b": b, "result": a * b})


@app.get("/divide/<int:a>/<int:b>")
def divide(a: int, b: int):
    if b == 0:
        return jsonify({"error": "Division by zero is not allowed"}), 400
    return jsonify({"operation": "divide", "a": a, "b": b, "result": a / b})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
