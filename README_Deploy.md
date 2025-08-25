
# 🚀 AI Travel Planner — מדריך פריסה כ‑Web App

מדריך זה יסביר איך להעלות את האפליקציה ל‑Streamlit Cloud ולהפוך אותה לאפליקציה ב‑iOS.

---
## ✅ שלב 1: פתיחת חשבון Streamlit Cloud
1. גשו ל‑<https://streamlit.io/cloud>
2. התחברו עם חשבון GitHub

---
## ✅ שלב 2: העלאת הקבצים ל‑GitHub
1. פתחו GitHub → צרו Repo חדש (למשל `ai-travel-webapp`)
2. העלו את כל התיקייה (כולל הקבצים:
   `app.py`, `planner.py`, `integrations/`, `export.py`, `data/mock/`,
   `requirements.txt`, `.env.example`, `Dockerfile`, `README.md`, `README_Deploy.md`)

---
## ✅ שלב 3: פריסה ב‑Streamlit Cloud
1. התחברו ל‑Streamlit Cloud
2. לחצו **New app**
3. בחרו את ה‑Repo וה‑Branch (למשל `main`)
4. App file = `app.py`
5. **Advanced settings** → **Environment variables**:
   - במצב דמו: `MOCK_MODE=true`
   - (אופציונלי) למצב חי: `MOCK_MODE=false` והוספת מפתחות `OPENAI_API_KEY`, `GOOGLE_API_KEY`, `OPENWEATHER_API_KEY`, `AMADEUS_API_KEY`, `AMADEUS_API_SECRET`.
6. לחצו **Deploy**

תקבלו כתובת ציבורית, למשל:
```
https://ai-travel-webapp.streamlit.app
```

---
## ✅ שלב 4: הפיכת הקישור לאפליקציה ב‑iOS
1. פתחו את הקישור ב‑**Safari** באייפון
2. הקליקו **Share** (כפתור השיתוף)
3. **Add to Home Screen**
4. תנו שם (למשל: "טיול חכם") → **Add**

עכשיו יש לכם אייקון במסך הבית שנראה כמו אפליקציה רגילה! 🎉

---
## ℹ️ הערות
- `MOCK_MODE=true` מאפשר שימוש מיידי ללא מפתחות API.
- ניתן לעדכן מטבע ברירת מחדל ב‑`.env` (`DEFAULT_CURRENCY=ILS`).
- פרטיות: הנתונים נשארים בצד הלקוח; חיבורים חיצוניים מתבצעים רק אם הזנתם מפתחות.

בהצלחה! ✈️
