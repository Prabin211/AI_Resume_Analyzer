import pandas as pd
import spacy
from spacy.matcher import PhraseMatcher


# Load spaCy model
nlp = spacy.load("en_core_web_sm")


# Load CSV skills
skills_df = pd.read_csv('analyzer/skills.csv')

skills = skills_df['skills'].dropna().tolist()


# Create Phrase Matcher
matcher = PhraseMatcher(nlp.vocab)


# Convert skills into spaCy patterns
patterns = [nlp.make_doc(skill.lower()) for skill in skills]

matcher.add("SKILLS", patterns)


def extract_skills(text):

    doc = nlp(text.lower())

    matches = matcher(doc)

    found_skills = set()

    for match_id, start, end in matches:

        skill = doc[start:end].text

        found_skills.add(skill)

    return list(found_skills)