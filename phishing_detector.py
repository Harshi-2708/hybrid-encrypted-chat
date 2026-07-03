import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import IsolationForest

# Training dataset (safe + suspicious examples)
training_data = [
    "Hello, how are you?",
    "Meeting at 5 PM tomorrow",
    "http://paypal-login.verify-account.com",
    "http://secure-update.microsoft-support.net",
    "http://free-gift-card.amazon-prize.info",
    "Your bank account needs verification",
    "Click here to reset your password"
]

# Convert text to numerical features
vectorizer = TfidfVectorizer()
X_train = vectorizer.fit_transform(training_data)

# Train Isolation Forest
model = IsolationForest(n_estimators=100, contamination=0.3, random_state=42)
model.fit(X_train)

def is_phishing_isolationforest(message: str) -> bool:
    """Detect phishing using Isolation Forest anomaly detection"""
    X_test = vectorizer.transform([message])
    prediction = model.predict(X_test)  # -1 = anomaly, 1 = normal
    return prediction[0] == -1
