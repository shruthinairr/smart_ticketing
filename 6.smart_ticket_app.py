import streamlit as st
import joblib
import pandas as pd
import os

# Load your model and vectorizer once
model = joblib.load("ticket_classifier_model.joblib")
vectorizer = joblib.load("tfidf_vectorizer.joblib")

template_map = {
    "Bug": "It looks like you're reporting a bug. Please provide steps to reproduce the issue and any error messages.",
    "Access": "This seems to be an access request or issue. Have you checked your permissions or requested access via the self-service portal?",
    "Query": "You seem to have a query. Could you provide more context or specifics so we can assist better?",
    "Outage": "This appears to be an outage report. Please mention if it's impacting multiple users or services.",
    "Request": "This is a service request. Please specify the details or approval if required."
}

FEEDBACK_FILE = "user_feedback.csv"

def predict_category(title, description):
    combined_text = title + " " + description
    vectorized = vectorizer.transform([combined_text])
    return model.predict(vectorized)[0]

def save_feedback(data):
    file_exists = os.path.isfile(FEEDBACK_FILE)
    df = pd.DataFrame([data])
    if file_exists:
        df.to_csv(FEEDBACK_FILE, mode='a', header=False, index=False)
    else:
        df.to_csv(FEEDBACK_FILE, index=False)

def main():
    st.title(" Smart Ticketing Tool with Feedback")

    # Initialize session state keys if not present
    if "title" not in st.session_state:
        st.session_state.title = ""
    if "description" not in st.session_state:
        st.session_state.description = ""
    if "predicted_cat" not in st.session_state:
        st.session_state.predicted_cat = None
    if "feedback" not in st.session_state:
        st.session_state.feedback = None
    if "corrected_cat" not in st.session_state:
        st.session_state.corrected_cat = None
    if "show_feedback_section" not in st.session_state:
        st.session_state.show_feedback_section = False

    # Ticket input
    st.session_state.title = st.text_input("Ticket Title", value=st.session_state.title)
    st.session_state.description = st.text_area("Ticket Description", value=st.session_state.description)

    if st.button("Predict Category"):
        if not st.session_state.title or not st.session_state.description:
            st.error("Please enter both title and description.")
            return
        st.session_state.predicted_cat = predict_category(st.session_state.title, st.session_state.description)
        st.session_state.feedback = None
        st.session_state.corrected_cat = None
        st.session_state.show_feedback_section = True

    if st.session_state.predicted_cat:
        suggestion = template_map.get(st.session_state.predicted_cat, "Thank you for your ticket.")
        st.success(f"Predicted Category: **{st.session_state.predicted_cat}**")
        st.info(f"Suggested Response:\n\n{suggestion}")

    # Show feedback section only after prediction
    if st.session_state.show_feedback_section:
        feedback = st.radio("Is this prediction correct?", ("Yes", "No"), index=0 if st.session_state.feedback is None else (0 if st.session_state.feedback == "Yes" else 1))
        st.session_state.feedback = feedback

        if feedback == "No":
            corrected_cat = st.selectbox("Please select the correct category:", list(template_map.keys()), index=0 if st.session_state.corrected_cat is None else list(template_map.keys()).index(st.session_state.corrected_cat))
            st.session_state.corrected_cat = corrected_cat
        else:
            st.session_state.corrected_cat = st.session_state.predicted_cat

        if st.button("Submit Feedback"):
            feedback_data = {
                "title": st.session_state.title,
                "description": st.session_state.description,
                "predicted_category": st.session_state.predicted_cat,
                "feedback": st.session_state.feedback,
                "corrected_category": st.session_state.corrected_cat
            }
            save_feedback(feedback_data)
            st.success("Thank you for your feedback! It has been saved.")

            # Reset everything for next ticket
            st.session_state.title = ""
            st.session_state.description = ""
            st.session_state.predicted_cat = None
            st.session_state.feedback = None
            st.session_state.corrected_cat = None
            st.session_state.show_feedback_section = False

if __name__ == "__main__":
    main()
