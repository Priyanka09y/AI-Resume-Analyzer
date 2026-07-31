# 📄 ResumeIQ — AI-Powered Resume Analyzer

An intelligent resume analysis tool that combines classic NLP techniques with generative AI to help candidates understand how well their resume matches a specific job description — and exactly what to improve.

Built as part of an AI/ML portfolio series targeting AI Engineer, ML Engineer, Data Scientist, and Data Analyst roles.

---

## 🚀 Features

- **PDF Resume Parsing** — extracts raw text from uploaded resumes using `pdfplumber`
- **NLP-Based Information Extraction** — detects skills, education, experience, and organizations using `spaCy` NER + keyword matching
- **TF-IDF + Cosine Similarity Match Score** — quantifies resume-to-job-description fit using classic vector space NLP (not just an LLM's opinion)
- **Prioritized Skill Gap Analysis** — ranks missing skills by their TF-IDF weight within the job description, showing candidates exactly what to focus on first for maximum score impact
- **AI-Generated Qualitative Feedback** — Google Gemini reviews the resume + JD + computed match data to provide strengths, weaknesses, rewritten bullet points, and quick wins
- **Downloadable PDF Report** — full analysis exported as a shareable PDF
- **Professional SaaS-style UI** — custom-themed dashboard built in Streamlit

---

## 🧠 How the Matching Algorithm Works

1. Resume and job description are each converted into **TF-IDF vectors** — numerical representations where a word's weight reflects how important it is to that specific document relative to general language use.
2. **Cosine similarity** is computed between the two vectors, producing a 0–100% match score based on the angle between them (not just word overlap).
3. A **curated skill keyword list** is checked against both texts to identify skills present in the job description but missing from the resume.
4. Each missing skill's **TF-IDF weight within the job description** determines its priority — a skill mentioned frequently and prominently in the JD is flagged as higher priority than one mentioned briefly.
5. Google Gemini is given this computed context (score + missing skills) and asked to generate grounded, specific feedback — rather than evaluating the resume from scratch, keeping AI output consistent with the underlying math.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| UI / Frontend | Streamlit + custom CSS |
| PDF Text Extraction | pdfplumber |
| NLP / Entity Recognition | spaCy (`en_core_web_sm`) |
| Similarity Scoring | scikit-learn (TF-IDF Vectorizer, Cosine Similarity) |
| Generative AI Feedback | Google Gemini API |
| PDF Report Generation | fpdf2 |
| Language | Python 3.10+ |

---

## 📂 Project Structure

```
ai-resume-analyzer/
├── app.py                 # Main Streamlit app — UI + orchestration
├── requirements.txt
├── .env                    # Gemini API key (not committed)
└── utils/
    ├── extractor.py         # PDF text extraction
    ├── parser.py            # Skill/education/experience extraction (spaCy + regex)
    ├── matcher.py            # TF-IDF match scoring + skill priority ranking
    ├── feedback.py           # Gemini-powered qualitative feedback
    └── report.py             # PDF report generation
```

---

## ⚙️ Setup & Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd ai-resume-analyzer

# Install dependencies
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# Add your Gemini API key
echo GEMINI_API_KEY=your_key_here > .env

# Run the app
streamlit run app.py
```

Get a free Gemini API key at [aistudio.google.com/apikey](https://aistudio.google.com/apikey).

---

## 📸 Screenshots

*(Add screenshots of your dashboard, match score view, and feedback section here)*

---

## 🔮 Future Improvements

- Expand skill keyword list with a larger curated/industry-specific database
- Add support for multiple resume formats (DOCX, plain text)
- Multi-JD comparison (match one resume against several job postings at once)
- Resume section-level scoring (e.g. separate scores for Skills vs Experience vs Projects)

---

## 👤 Author

Built as part of an ongoing AI/ML portfolio project series.
