import streamlit as st
import joblib

# Load saved model and vectorizer
model = joblib.load("ticket_classifier_model.joblib")
vectorizer = joblib.load("tfidf_vectorizer.joblib")

# Mapping of category to suggestion (simulated LLM response)
template_map = {
    "Bug": "It looks like you're reporting a bug. Please provide steps to reproduce the issue and any error messages.",
    "Access": "This seems to be an access request or issue. Have you checked your permissions or requested access via the self-service portal?",
    "Query": "You seem to have a query. Could you provide more context or specifics so we can assist better?",
    "Outage": "This appears to be an outage report. Please mention if it's impacting multiple users or services.",
    "Request": "This is a service request. Please specify the details or approval if required."
}

def predict_category(title: str, description: str) -> str:
    combined_text = title + " " + description
    vectorized_text = vectorizer.transform([combined_text])
    prediction = model.predict(vectorized_text)[0]
    return prediction

def main():
    st.title(" Smart Ticketing Tool")
    st.write("Enter ticket details below:")

    title = st.text_input("Ticket Title")
    description = st.text_area("Ticket Description")

    if st.button("Predict Category"):
        if not title or not description:
            st.error("Please enter both title and description.")
        else:
            category = predict_category(title, description)
            suggestion = template_map.get(category, "Thank you for submitting your ticket. We will review and get back to you soon.")

            st.success(f"Predicted Category: **{category}**")
            st.info(f"Suggested Response:\n\n{suggestion}")

if __name__ == "__main__":
    main()

