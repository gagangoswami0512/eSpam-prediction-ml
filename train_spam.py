#imports
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

#load data
data = pd.read_csv("mail_data.csv")
data["Category"] = data["Category"].map({"spam": 1, "ham": 0})

X = data["Message"]
y = data["Category"]

#split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

#vectorizer 
tfidf = TfidfVectorizer(
    stop_words="english",
    lowercase=True
)

X_train_vec = tfidf.fit_transform(X_train)

#model 
model = LogisticRegression()
model.fit(X_train_vec, y_train)

#save artifacts 
joblib.dump(model, "backend/spam_model.pkl")
joblib.dump(tfidf, "backend/tfidf.pkl")
