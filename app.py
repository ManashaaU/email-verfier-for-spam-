
from flask import Flask, request, jsonify, render_template
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("mailguard_model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    email = data.get("email", "").strip()

    if not email:
        return jsonify({"error": "Email cannot be empty"}), 400

    prediction = int(model.predict([email])[0])

    if hasattr(model, "predict_proba"):
        confidence = float(
            max(model.predict_proba([email])[0]) * 100
        )
    else:
        confidence = None

    return jsonify({
        "prediction": "Spam" if prediction == 1 else "Not Spam",
        "confidence": round(confidence, 2) if confidence is not None else None
    })


if __name__ == "__main__":
    app.run(debug=True)

initialize_database()

if __name__ == "__main__":
    app.run(debug=False)