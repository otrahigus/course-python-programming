from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

file_path = "M_Dhimas_Agung_Sugiharto_Resume.pdf"

c = canvas.Canvas(file_path, pagesize=A4)
text = c.beginText(40, 800)

resume_text = """
M. Dhimas Agung Sugiharto
Aspiring NLP / Data Annotator
Indonesia | Email | LinkedIn

PROFESSIONAL SUMMARY
English Education graduate with a strong interest in Natural Language Processing (NLP)
and language technology. Currently enhancing technical skills through an intensive NLP
Bootcamp at Indonesia AI, with hands-on experience in text preprocessing, tokenization,
and basic NLP workflows. Strong linguistic awareness, attention to detail, and data accuracy.

EDUCATION
University of Brawijaya, Malang
Bachelor’s Degree in English Education (Linguistics Focus), 2017–2021

Golden English Training Area
D1 Program – English / Language Arts Teacher Education, 2016–2017

TECHNICAL TRAINING
Natural Language Processing Bootcamp – Indonesia AI (Dec 2025 – Present)
• Text preprocessing and tokenization
• Python-based NLP workflows
• Basic machine learning concepts

PROFESSIONAL EXPERIENCE
English Tutor – FLIP English School (2021 – Present)
Sales Support Administrator – MAC Valves Inc. (2021 – 2023)
Working Holiday Visa – Australia (2023 – 2025)

SKILLS
Python, NLP, Text Preprocessing, Attention to Detail, Linguistic Analysis

HONORS & AWARDS
FIB Awards – International Achievement (2019)
Academic Achievement Improvement Scholarship (2018)
"""

for line in resume_text.split("\n"):
    text.textLine(line)

c.drawText(text)
c.save()
