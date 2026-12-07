
from flask import Flask, request, jsonify, render_template
import joblib
import sqlite3
from datetime import datetime, timezone

app = Flask(__name__)

# Load trained model
model = joblib.load("mailguard_model.pkl")

# Database configuration
DATABASE = "mailguard.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS classification_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email_text TEXT NOT NULL,
            prediction TEXT NOT NULL,
            confidence REAL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Initialize database after defining the function
initialize_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}

    email = data.get("email", "").strip()

    if not email:
        return jsonify({"error": "Email cannot be empty"}), 400

    prediction = int(model.predict([email])[0])

    if hasattr(model, "predict_proba"):
        confidence = float(max(model.predict_proba([email])[0]) * 100)
    else:
        confidence = None

    result = "Spam" if prediction == 1 else "Not Spam"

    # Save classification to database
    conn = get_db_connection()

    conn.execute("""
        INSERT INTO classification_history
        (email_text, prediction, confidence, created_at)
        VALUES (?, ?, ?, ?)
    """, (
        email,
        result,
        confidence,
        datetime.now(timezone.utc).isoformat()
    ))

    conn.commit()
    conn.close()

    return jsonify({
        "prediction": result,
        "confidence": round(confidence, 2) if confidence is not None else None
    })


@app.route("/history", methods=["GET"])
def history():
    conn = get_db_connection()

    records = conn.execute("""
        SELECT * FROM classification_history
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return jsonify([dict(record) for record in records])


if __name__ == "__main__":
    app.run(debug=False)
