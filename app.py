from flask import Flask, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

# Load model
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return "Disease Prediction API Running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    age = data["age"]
    fever = data["fever"]
    cough = data["cough"]
    diabetes = data["diabetes"]

    input_data = np.array([[age, fever, cough, diabetes]])

    prediction = model.predict(input_data)[0]

    result = "Disease Detected" if prediction == 1 else "No Disease"

    return jsonify({"prediction": result})

if __name__ == "__main__":
    app.run(debug=True)