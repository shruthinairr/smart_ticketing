import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, classification_report

# 1. Load the dataset
df = pd.read_csv("sample_ticket.csv")

# 2. Preprocess text
df['text'] = df['title'] + " " + df['description']

# 3. Encode text using TF-IDF
vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
X = vectorizer.fit_transform(df['text'])

# 4. Labels (target = category)
y = df['category']

# 5. Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(" Data split done:", X_train.shape, X_test.shape)

# 6. Train baseline model
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)
print(" Model trained.")

# 7. Evaluate performance
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, average='weighted')
print(f" Accuracy: {accuracy:.2f}")
print(f" F1 Score: {f1:.2f}")
print("\n Classification Report:\n", classification_report(y_test, y_pred))

# 8. Save model and vectorizer
joblib.dump(model, "ticket_classifier_model.joblib")
joblib.dump(vectorizer, "tfidf_vectorizer.joblib")
print(" Model and vectorizer saved to disk.")
