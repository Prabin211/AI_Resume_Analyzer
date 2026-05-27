# 🚀 AI Resume Analyzer

An AI-powered ATS Resume Analyzer built using Django, NLP, spaCy, and Machine Learning techniques to evaluate resumes against job descriptions.

---

# 🌟 Features

✅ ATS Match Score Calculation  
✅ Resume Parsing from PDF  
✅ NLP-Based Skill Extraction  
✅ Missing Skills Detection  
✅ Resume Error Detection  
✅ AI Resume Suggestions  
✅ Interactive Dashboard & Charts  
✅ Auto Resume Cleanup  
✅ Modern Responsive UI  

---

# 🧠 Tech Stack

## Backend
- Django
- Python

## Frontend
- HTML
- CSS
- Bootstrap
- Chart.js

## AI / NLP
- spaCy
- scikit-learn
- TF-IDF Vectorization
- Cosine Similarity

## File Processing
- pdfplumber

---

# 📸 Project Preview

## Home Page

- Upload Resume
- Paste Job Description
- Analyze ATS Match

## ATS Dashboard

- ATS Match Score
- Matched Skills
- Missing Skills
- Resume Errors
- AI Suggestions
- Analytics Chart

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/AI_Resume_Analyzer.git
cd AI_Resume_Analyzer
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 3️⃣ Install Requirements

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Install spaCy Model

```bash
python -m spacy download en_core_web_sm
```

---

## 5️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 6️⃣ Run Server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

---

# 📂 Project Structure

```bash
AI_Resume_Analyzer/
│
├── analyzer/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── skill_extractor.py
│   ├── error_checker.py
│   ├── skills.csv
│
├── config/
│
├── media/
├── static/
├── templates/
│   └── home.html
│
├── manage.py
├── requirements.txt
```

---

# 🧠 How ATS Score Works

The system compares:
- Resume Content
- Job Description

Using:
- TF-IDF Vectorization
- Cosine Similarity

```python
similarity = cosine_similarity(matrix[0:1], matrix[1:2])
```

ATS score is calculated as:

```python
ats_score = similarity * 100
```

---

# 🔍 NLP Skill Extraction

The project uses:
- spaCy NLP
- PhraseMatcher
- CSV Skills Dataset

to intelligently detect:
- matched skills
- missing skills

---

# 📊 Dashboard Analytics

The dashboard visualizes:
- ATS Score
- Skill Match Ratio
- Missing Skills
- Resume Insights

using:

- Chart.js

---

# 🚨 Resume Error Detection

The system detects:
- Missing Email
- Missing Phone Number
- Missing Sections
- Short Resume Content
- Weak ATS Matching

---

# 💡 AI Suggestions

The analyzer provides:
- Resume improvement suggestions
- Keyword optimization hints
- ATS enhancement recommendations

---

# 🛠️ Libraries Used

| Library | Purpose |
|---|---|
| Django | Backend Framework |
| spaCy | NLP Processing |
| scikit-learn | ATS Matching |
| pdfplumber | PDF Text Extraction |
| pandas | CSV Skill Dataset |
| Chart.js | Dashboard Charts |
| Bootstrap | Responsive UI |

---

# 📈 Future Improvements

- User Authentication
- Resume History Dashboard
- Gemini/OpenAI Integration
- Semantic Search
- Sentence Transformers
- AI Chat Assistant
- Resume PDF Report Download
- Multi Resume Ranking

---

# 👨‍💻 Author

## Prabin Dewan

B.Tech CSE Graduate  
AI/ML & Backend Developer

---

# ⭐ If You Like This Project

Give this repository a star ⭐ on GitHub.
