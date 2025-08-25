
from io import BytesIO
from docx import Document
from docx.shared import Pt


def export_to_docx(plan: dict) -> BytesIO:
    doc = Document()
    doc.add_heading(f"מסלול טיול — {plan.get('destination','')}", level=0)
    doc.add_paragraph(plan.get('summary',''))

    doc.add_heading("מסלול יומי", level=1)
    for day in plan.get('itinerary', []):
        doc.add_heading(f"יום {day['day']} — {day['title']}", level=2)
        for part in ('morning','afternoon','evening'):
            p = doc.add_paragraph()
            run = p.add_run(day.get(part,''))
            run.font.size = Pt(11)
        if day.get('tips'):
            doc.add_paragraph(f"טיפ: {day['tips']}")

    if plan.get('flights'):
        doc.add_heading("טיסות מוצעות", level=1)
        for f in plan['flights']:
            doc.add_paragraph(f"{f.get('airline')} {f.get('from')}→{f.get('to')} | יציאה: {f.get('depart')} | הגעה: {f.get('arrive')} | מחיר: {f.get('price')}")

    if plan.get('weather'):
        doc.add_heading("מזג אוויר", level=1)
        for w in plan['weather']:
            doc.add_paragraph(f"{w.get('date')}: {w.get('temp_c')}°C — {w.get('desc')}")

    if plan.get('places'):
        doc.add_heading("מקומות מומלצים", level=1)
        for p in plan['places']:
            doc.add_paragraph(f"{p.get('name')} ({p.get('type')}) ⭐ {p.get('rating')} — {p.get('address')}")

    bio = BytesIO()
    doc.save(bio)
    bio.seek(0)
    return bio
