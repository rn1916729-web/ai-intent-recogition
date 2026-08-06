from pdb import run

from flask import Flask, request, jsonify
import joblib
from sklearn import pipeline

# Create Flask application
app = Flask(__name__)

# Load trained pipeline
pipeline = joblib.load("model/artifacts/vectorizer.pkl")
@app.route("/")
def home():
    return "Intent Classifier API is Running"


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    text = data["text"]

    prediction = pipeline .predict([text])

    return jsonify({
        "text": text,
        "intent": prediction[0]
    })


if __name__ == "__main__":
    app.run(debug=True)

   