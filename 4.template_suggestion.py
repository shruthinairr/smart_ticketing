import joblib

# Load model and vectorizer safely
def load_model_and_vectorizer():
    try:
        model = joblib.load("ticket_classifier_model.joblib")
        vectorizer = joblib.load("tfidf_vectorizer.joblib")
        print("Model and vectorizer loaded successfully.")
        return model, vectorizer
    except FileNotFoundError:
        print("Model or vectorizer file not found")
        return None, None

model, vectorizer = load_model_and_vectorizer()

def get_suggestion(category: str, ticket_text: str) -> str:

    suggestions = {
        "Bug": "It looks like you're reporting a bug. Please provide steps to reproduce the issue and any error messages.",
        "Access": "This seems to be an access request or issue. Have you checked your permissions or requested access via the self-service portal?",
        "Query": "You have a general query. We will get back to you shortly with the information.",
        "Outage": "An outage is reported. Our team is investigating the issue and will provide updates.",
        "Request": "This is a service request. Please specify the details or approval if required."
    }
    return suggestions.get(category, "Thank you for submitting your ticket. We will review and get back to you soon.")

def predict_category_and_suggest(title: str, description: str):
    if model is None or vectorizer is None:
        return None, "Model not loaded."

    # Combine and preprocess text
    combined_text = title + " " + description
    
    # Vectorize
    vectorized_text = vectorizer.transform([combined_text])
    
    # Predict category
    predicted_category = model.predict(vectorized_text)[0]
    
    # Get  suggestion
    suggestion = get_suggestion(predicted_category, combined_text)
    
    return predicted_category, suggestion

if __name__ == "__main__":
    # Example user input
    sample_title = "App crashes when saving data"
    sample_description = "Every time I try to save, the app crashes with error code 500."

    category, suggestion = predict_category_and_suggest(sample_title, sample_description)

    if category:
        print(f"Predicted category: {category}")
    print(f"Suggested template:\n{suggestion}")
