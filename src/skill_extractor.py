import spacy
import pandas as pd

nlp = spacy.load("en_core_web_sm")

def load_skills():
    """
    Load skills from CSV.
    """
    df = pd.read_csv("data/skills.csv")
    return df.iloc[:, 0].str.lower().tolist()

def extract_skills(text, skills_list):
    """
    Extract skills from text using spaCy.
    """
    doc = nlp(text.lower())
    extracted = []
    for token in doc:
        if token.text in skills_list and token.text not in extracted:
            extracted.append(token.text)
    return extracted