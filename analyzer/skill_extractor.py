import spacy
from spacy.matcher import PhraseMatcher
import os

# load spaCy model
nlp = spacy.load("en_core_web_sm")


def load_skills():

    skills = []

    file_path = os.path.join(os.path.dirname(__file__), "skills.txt")

    with open(file_path, "r") as file:

        for line in file:
            skills.append(line.strip().lower())

    return skills


def extract_skills(resume_text):

    resume_text = resume_text.lower()

    skills_list = load_skills()

    detected_skills = []

    for skill in skills_list:

        if skill in resume_text:
            detected_skills.append(skill)

    return detected_skills