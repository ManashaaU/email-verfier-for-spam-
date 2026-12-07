# MailGuard – Email Spam Classification System

MailGuard is a machine learning-based web application that classifies emails as **Spam** or **Not Spam**. It provides a simple web interface where users can submit email content, view classification results, and access a history of previous predictions.

The project combines a Python machine learning model, Flask backend, HTML/CSS/JavaScript frontend, and SQLite database.

## Features

- **Email Classification:** Predicts whether an email is Spam or Not Spam using a trained machine learning model.
- **Confidence Score:** Displays the model's prediction confidence when probability estimation is supported.
- **Web Interface:** Provides a simple interface for submitting email content and viewing results.
- **Classification History:** Stores previous predictions in an SQLite database.
- **REST API:** Uses Flask endpoints to handle email classification and retrieve prediction history.
- **Input Validation:** Handles empty email submissions.

## Tech Stack

| Component | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn, Joblib |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Deployment | Render |
| Version Control | Git, GitHub |

## Project Architecture

```text
                 USER
                   |
                   v
          HTML / CSS / JavaScript
                   |
                   v
              Flask Backend
                   |
             POST /predict
                   |
                   v
           Trained ML Model
           (mailguard_model.pkl)
                   |
                   v
          Spam / Not Spam Result
                   |
             +-----+-----+
             |           |
             v           v
        Web Response   SQLite DB
                         |
                         v
                  Classification
                      History
```

## Project Structure

```text
mailguard/
│
├── app.py
├── mailguard_model.pkl
├── mailguard.db
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── .gitignore
```

## How It Works

1. The user enters an email's content through the web interface.
2. JavaScript sends the email text to the Flask backend using a POST request.
3. Flask passes the input to the pre-trained machine learning model.
4. The model predicts whether the email is Spam or Not Spam.
5. If supported by the model, a confidence score is calculated using `predict_proba()`.
6. The prediction is returned to the frontend and displayed to the user.
7. The email, classification result, confidence score, and timestamp are stored in SQLite.
8. Users can retrieve previous classifications through the history endpoint.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Loads the homepage |
| POST | `/predict` | Classifies the submitted email |
| GET | `/history` | Retrieves previous classification records |

### Example API Request

**POST `/predict`**

```json
{
  "email": "Congratulations! You have won a cash prize. Claim now!"
}
```

### Example API Response

```json
{
  "prediction": "Spam",
  "confidence": 98.5
}
```

*The confidence value above is illustrative. Actual output depends on the trained model.*

## Dataset

The project uses the Kaggle Spam Email Dataset:

[Spam Email Dataset – Kaggle](https://www.kaggle.com/datasets/jackksoncsie/spam-email-dataset)

The dataset is used to train the machine learning model to distinguish spam emails from legitimate emails.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ManashaaU/email-verfier-for-spam-.git
cd email-verfier-for-spam-
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open in your browser

```text
http://127.0.0.1:5000/
```

## Deployment

The application is configured for deployment using Render.

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app --bind 0.0.0.0:$PORT`

## Future Enhancements

- Compare multiple machine learning algorithms.
- Improve classification performance through text preprocessing and feature engineering.
- Add evaluation metrics such as Precision, Recall, F1-score, and Confusion Matrix.
- Introduce user authentication and personalized classification history.
- Migrate to PostgreSQL for persistent cloud database storage.
- Improve the user interface with email statistics and visual analytics.

## Author

**Manashaa Umapathy**

Final-Year Computer Science and Engineering Student

[GitHub](https://github.com/ManashaaU)

---

*MailGuard is an academic and learning project demonstrating machine learning-based text classification and full-stack web application development.*
