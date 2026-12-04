# 📧 Email Spam Detection using Machine Learning

This is a Machine Learning project that I built to classify email messages as **Spam or Not Spam (Ham)**.

The main goal of this project was to understand how text data can be processed and used to train a Machine Learning model. I used TF-IDF for text feature extraction and Logistic Regression for classification.

I also created a simple frontend using Streamlit and connected it to a FastAPI backend. The project is Dockerized so that both services can run together.

## 🚀 What does this project do?

- Takes an email message as input.
- Processes the text using TF-IDF Vectorization.
- Predicts whether the message is Spam or Not Spam.
- Displays the prediction through a simple Streamlit interface.
- Uses FastAPI to handle predictions in the backend.

## 🛠️ Technologies Used

- **Python** – Main programming language
- **Pandas & NumPy** – Data handling
- **Scikit-learn** – Machine Learning
- **TF-IDF Vectorizer** – Converting text into numerical features
- **Logistic Regression** – Classification algorithm
- **FastAPI** – Backend API
- **Streamlit** – Frontend
- **Joblib** – Saving the trained model
- **Docker & Docker Compose** – Running the application in containers

## 🧠 How I Built It

1. Started with an email dataset containing spam and non-spam messages.
2. Cleaned and prepared the text data for training.
3. Used TF-IDF Vectorization to convert text into numerical features.
4. Trained a Logistic Regression model on the processed data.
5. Saved the trained model and vectorizer using Joblib.
6. Created a FastAPI backend to handle user input and generate predictions.
7. Built a Streamlit frontend where users can enter an email and check its classification.
8. Used Docker Compose to run the frontend and backend together.

## 📂 Project Structure

```text
eSpam-prediction-ml/
│
├── backend/
│   ├── app.py
│   ├── spam_model.pkl
│   └── tfidf.pkl
│
├── frontend/
│   └── app.py
│
├── train_spam.py
├── mail_data.csv
├── requirements.txt
│
├── Dockerfile.backend
├── Dockerfile.frontend
├── docker-compose.yaml
│
└── README.md
```

## ⚙️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/gagangoswami0512/eSpam-prediction-ml.git

cd eSpam-prediction-ml
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux:**
```bash
source .venv/bin/activate
```

### 3. Install the required
