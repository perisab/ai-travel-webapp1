
# AI Travel Agent — No‑Code Starter

אפליקציית Web לתכנון טיולים עם ממשק גרפי. עובדת במצב דמו (Mock) ללא מפתחות API, וניתן להפעיל חיבורים חיים (מזג אוויר/מקומות/טיסות) עם מפתחות.

## תכונות
- הזנת פרטי טיול → **מסלול יומי** (בוקר/צהריים/ערב + טיפ)
- **ייצוא ל‑Word (DOCX)**
- **Mock Mode** כברירת מחדל (ללא מפתחות)
- אינטגרציות אופציונליות: OpenWeather / Google Places / Amadeus

## הרצה מקומית (אופציונלי)
```bash
python -m venv .venv
# Windows: .venv\Scriptsctivate
# Mac/Linux:
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
streamlit run app.py
```

## פריסה ל‑Streamlit Cloud
ראה/י `README_Deploy.md` למדריך צעד-אחר-צעד.
