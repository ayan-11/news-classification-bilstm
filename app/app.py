
from flask import Flask, render_template, request, jsonify
from app.model import NewsClassifier
import os

app = Flask(__name__)

# Model checkpoint path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "artifacts",
    "news_bilstm_model.pth"
)

# Load the model once when the application starts
classifier = NewsClassifier(MODEL_PATH)


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json(silent=True) or {}

        article = data.get("article", "")

        result = classifier.predict(article)

        return jsonify({
            "success": True,
            "result": result
        })

    except ValueError as error:

        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    except Exception:

        app.logger.exception("Prediction failed")

        return jsonify({
            "success": False,
            "error": "An unexpected error occurred during prediction."
        }), 500


@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "healthy",
        "model": "BiLSTM",
        "device": str(classifier.device)
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
