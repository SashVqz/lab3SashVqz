# Lab 3 – SpecLab

Álvaro Vázquez

## Models

- Chat and generation: gemini-3.6-flash (fallback: gemini-flash-lite-latest)
- Embeddings: gemini-embedding-001
- Vector store: Qdrant (local, 46 documents)

## Demo flow

1. "I want a web app for astronomy students to upload FITS files with light curves of variable stars, plot them and estimate their period."
2. "Users are students and their professors. Students upload files, clean bad points (outliers, gaps) and run the period detection. Professors create assignments and review the students' results."
3. "The period should be estimated with a Lomb-Scargle periodogram, and the student can see the phase-folded curve. Results can be exported: the cleaned curve as CSV and the plot as PNG."

   → Generate PRD
4. "Change: professors must also be able to leave a comment on each student result, and the student gets notified."

   → Generate PRD
5. "Backend in Python with FastAPI, because astropy is Python. Database PostgreSQL. Frontend in React."
6. "Deployment with Docker on the university server. Login with university accounts. Students' data must not be public."

   → Generate technical document

## Run

```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/streamlit run app.py
```
