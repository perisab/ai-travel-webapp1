
import os
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

# --- LLM Wrapper ---
def detect_llm_backend() -> str:
    if os.getenv("AZURE_OPENAI_API_KEY") and os.getenv("AZURE_OPENAI_ENDPOINT") and os.getenv("AZURE_OPENAI_DEPLOYMENT"):
        return "Azure OpenAI (chat.completions)"
    if os.getenv("OPENAI_API_KEY"):
        return "OpenAI API"
    return "Mock LLM (ללא מפתח)"


def call_llm(prompt: str) -> str:
    """Call an LLM if keys exist; else return a simple heuristic response."""
    # Azure OpenAI
    if os.getenv("AZURE_OPENAI_API_KEY") and os.getenv("AZURE_OPENAI_ENDPOINT") and os.getenv("AZURE_OPENAI_DEPLOYMENT"):
        try:
            from openai import AzureOpenAI
            client = AzureOpenAI(
                api_key=os.getenv("AZURE_OPENAI_API_KEY"),
                api_version="2024-02-15-preview",
                azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            )
            deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
            resp = client.chat.completions.create(
                model=deployment,
                messages=[
                    {"role":"system","content":"You are a helpful travel planner. Respond in Hebrew."},
                    {"role":"user","content":prompt},
                ],
                temperature=0.7,
            )
            return resp.choices[0].message.content
        except Exception as e:
            return f"[LLM שגיאה Azure] {e}
המשך במצב דמו: " + _mock_text_response(prompt)

    # OpenAI
    if os.getenv("OPENAI_API_KEY"):
        try:
            from openai import OpenAI
            client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
            resp = client.chat.completions.create(
                model=model,
                messages=[
                    {"role":"system","content":"You are a helpful travel planner. Respond in Hebrew."},
                    {"role":"user","content":prompt},
                ],
                temperature=0.7,
            )
            return resp.choices[0].message.content
        except Exception as e:
            return f"[LLM שגיאה OpenAI] {e}
המשך במצב דמו: " + _mock_text_response(prompt)

    # Fallback mock
    return _mock_text_response(prompt)


def _mock_text_response(prompt: str) -> str:
    return (
        "תודה! יצרתי עבורך מסלול ידידותי בהתאם לפרטי הנסיעה. "
        "כולל המלצות אוכל, היסטוריה והליכה ברגל."
    )


# --- Mock Data ---
import json, pathlib
DATA_DIR = pathlib.Path(__file__).parent / 'data' / 'mock'


def load_mock(filename: str):
    p = DATA_DIR / filename
    if p.exists():
        with open(p, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


# --- Integrations (optional) ---
from integrations.weather import get_weather_forecast
from integrations.places import search_places
from integrations.flights import search_flights


# --- Planner ---
def plan_itinerary(origin: str, destination: str, days: int, interests: List[str], budget: str, notes: str, currency: str, mock_mode: bool) -> Dict[str, Any]:
    # Build a planning prompt
    prompt = f"""
    יעד: {destination}
    מוצא: {origin}
    מספר ימים: {days}
    תחומי עניין: {', '.join(interests)}
    תקציב: {budget}
    הערות: {notes}

    נא לבנות מסלול יומי מפורט וקצר בעברית: לכל יום בוקר/צהריים/ערב + טיפ לוגיסטי קצר. שלב אטרקציות אוכל/תרבות/טבע לפי העניין והתקציב. הימנע מתורים ארוכים והצע חלופות.
    """

    summary = call_llm(prompt)

    # Simple structured itinerary using the summary as base text
    itinerary = []
    for d in range(1, days+1):
        itinerary.append({
            "day": d,
            "title": f"יום {d} ב{destination}",
            "morning": f"בוקר: סיור רגלי קל במרכז ההיסטורי של {destination} + קפה ומאפה.",
            "afternoon": f"צהריים: מוזיאון/גלריה בהתאם לעניין ({', '.join(interests)}). ארוחת צהריים ידידותית לתקציב {budget}.",
            "evening": f"ערב: שכונה תוססת, בר/מסעדה עם אוכל מקומי. הליכה קצרה לאורך נקודת עניין.",
            "tips": "קנו כרטיסים מראש לאטרקציות המרכזיות כדי לחסוך תורים."
        })

    # Enrich with optional integrations or mock
    if mock_mode:
        weather = load_mock('weather_rome.json') if destination.lower().startswith('rom') else []
        places = load_mock('places_rome.json') if destination.lower().startswith('rom') else []
        flights = load_mock('flights_tlv_rome.json') if ('tel' in origin.lower() and destination.lower().startswith('rom')) else []
    else:
        weather = get_weather_forecast(destination)
        places = search_places(destination, interests)
        flights = search_flights(origin, destination, days)

    return {
        "summary": summary,
        "itinerary": itinerary,
        "weather": weather,
        "places": places,
        "flights": flights,
        "currency": currency,
        "destination": destination,
    }
