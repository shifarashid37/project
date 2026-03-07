from flask import Flask, render_template, request, jsonify
import math

# create Flask app with explicit folder paths (defaults already match project structure)
app = Flask(__name__, static_folder="static", template_folder="templates")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.json
    expression = data.get("expression")

    try:
        # Safe evaluation
        allowed_names = {
            "sqrt": math.sqrt,
            "pow": pow,
            "abs": abs,
            "round": round
        }

        result = eval(expression, {"__builtins__": None}, allowed_names)
        return jsonify({"result": result})
    except Exception:
        return jsonify({"error": "Invalid Expression"}), 400

if __name__ == "__main__":
    # local development server
    app.run(debug=True, host="0.0.0.0", port=5000)
