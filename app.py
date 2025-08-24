import streamlit as st
import spacy
import re
import json


# Load trained spaCy model
nlp = spacy.load("ner_model")

st.title("📄 Resume Entity Extractor (Demo)")
st.write("Paste resume text below and extract entities like **Name, Degree, College, Phone, Email**")
st.write("**Note:** This is a demo extracting basic entities. For a polished version, please contact.")

# --------------------------
# Regex function for phone + email
def extract_email_phone(text):
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(email_pattern, text)

    phone_pattern = r'(\+91[\s\-]?\d{10}|\d{10})'
    phones = re.findall(phone_pattern, text)

    return emails, phones

# --------------------------
# Function to parse resume (NER + Regex Fallback)
def parse_resume(text):
    allowed_labels = {"NAME", "DEGREE", "COLLEGE"}

    doc = nlp(text)
    ner_data = {"Name": [], "Degree": [], "College": [], "Email": [], "Phone": []}

    # Add NER entities
    for ent in doc.ents:
        if ent.label_ in allowed_labels:
            if ent.label_ == "NAME":
                ner_data["Name"].append(ent.text)
            elif ent.label_ == "DEGREE":
                ner_data["Degree"].append(ent.text)
            elif ent.label_ == "COLLEGE":
                ner_data["College"].append(ent.text)

    # Add regex fallback for phone + email
    emails, phones = extract_email_phone(text)
    ner_data["Email"].extend(emails)
    ner_data["Phone"].extend(phones)

    return ner_data

# --------------------------
# Streamlit UI
resume_text = st.text_area("Paste Resume Text Here:", height=200)

if st.button("Extract Entities"):
    if resume_text.strip():
        entities = parse_resume(resume_text)
        st.json(entities)
    else:
        st.warning("⚠️ Please paste some resume text first.")

# Example resumes
st.subheader("📌 Try with Example Resumes")
examples = [
    """Rahul Sharma
       6+ years
       M.Tech in Computer Science, IIT Delhi
       rahul.sharma@example.com
       +919876543210""",
    
    """Suman Roy
       MBA in Finance, IIM Bangalore
       8 yrs
       suman.roy@gmail.com
       9876543210""",

    """Rohit Mehta
       B.Tech in Computer Science, Delhi University
       rohit123@yahoo.com
       9123456789"""
]

for i, ex in enumerate(examples, 1):
    if st.button(f"Use Example {i}"):
        resume_text = ex
        st.text_area("Paste Resume Text Here:", value=resume_text, height=200)
