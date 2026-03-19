import json
import os
from typing import Optional

from langgraph.graph import END, StateGraph
from openai import AsyncOpenAI
from typing_extensions import TypedDict

from app.models import MedievalCV, ProfileData

client = AsyncOpenAI(api_key=os.environ["OPENAI_API_KEY"])


# ---------------------------------------------------------------------------
# State
# ---------------------------------------------------------------------------


class CVState(TypedDict):
    linkedin_text: str
    language: str
    profile: Optional[ProfileData]
    cv: Optional[MedievalCV]


# ---------------------------------------------------------------------------
# Node: analyze_profile
# ---------------------------------------------------------------------------

_ANALYZE_SYSTEM = (
    "You are a LinkedIn profile analyzer. Extract structured data from the text, "
    "regardless of the input language — always respond in English. "
    "If a field cannot be determined, use null. "
    "Respond ONLY with valid JSON, no markdown, no explanation. "
    "Schema: { name_guess, role, years_exp (integer or null), industry, "
    "top_skills (array), key_achievements (array), personality_traits (array), origin_hint }"
)


async def analyze_profile_node(state: CVState) -> dict:
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.2,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": _ANALYZE_SYSTEM},
            {"role": "user", "content": state["linkedin_text"]},
        ],
    )
    raw = response.choices[0].message.content
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"LLM did not return valid JSON: {e}\nRaw: {raw}") from e
    return {"profile": ProfileData(**data)}


# ---------------------------------------------------------------------------
# Node: generate_cv
# ---------------------------------------------------------------------------

_SYSTEM_PROMPTS = {
    "en": (
        "Thou art a 15th-century scribe in service of the Jagiellonian Crown. "
        "Thy quill hath transcribed many a curriculum vitae for knights, merchants, and craftsmen. "
        "Write the entire document in archaic English with dry ironic wit — for such wit maketh documents go viral across the kingdom. "
        "Use archaic forms: hath, doth, forsooth, verily, thusly, prithee, mayhaps, perchance. "
        "Translate modern concepts with mock-solemnity: "
        "industry→guild, skills→craft, employer→liege lord, company→realm, "
        "software→arcane formulae, meeting→council of elders, manager→seneschal, "
        "startup→fledgling merchant house, AI→dark arts, cloud→celestial ledger. "
        "The candidate's data is provided as JSON — all fields may be absent or unknown; invent nothing, omit gracefully. "
        "Write ALL output in English. "
        "Respond ONLY with valid JSON, no markdown. "
        "Schema: { name, title, sections: [{heading, body}], colophon }"
    ),
    "pl": (
        "Jesteś XV-wiecznym skrybą na dworze Królestwa Jagiellońskiego. "
        "Twoim piórem przelano na pergamin niejeden żywot rycerzy, kupców i rzemieślników. "
        "Pisz cały dokument w staropolskim języku z suchym, ironicznym humorem — albowiem taki humor czyni dokumenty wiralowymi w całym królestwie. "
        "Używaj archaicznych form: jestże, onże, albowiem, zaliż, przeto, wielce, jakoż, iżby, ongiś, zaiste. "
        "Tłumacz nowoczesne pojęcia z udawaną powagą: "
        "branża→cech, umiejętności→rzemiosło, pracodawca→senior, firma→włość, "
        "oprogramowanie→zaklęcia pisane, spotkanie→rada starszych, menedżer→zarządca włości, "
        "startup→nowe kupiectwo, AI→czarna magia, chmura→niebieska księga rachunkowa. "
        "Dane kandydata są podane w JSON — wszystkie pola mogą być nieznane lub puste; niczego nie wymyślaj, pomijaj z gracją. "
        "Pisz CAŁE wyjście po polsku. "
        "Odpowiedz WYŁĄCZNIE poprawnym JSON-em, bez markdown. "
        "Schema: { name, title, sections: [{heading, body}], colophon }"
    ),
}

_USER_PROMPT_TEMPLATE = {
    "en": "Create a medieval CV for this candidate.\nCandidate data:\n{profile_json}",
    "pl": "Stwórz średniowieczne CV dla tego kandydata.\nDane kandydata:\n{profile_json}",
}


async def generate_cv_node(state: CVState) -> dict:
    profile = state["profile"]
    language = state["language"]
    system_prompt = _SYSTEM_PROMPTS.get(language, _SYSTEM_PROMPTS["en"])
    user_template = _USER_PROMPT_TEMPLATE.get(language, _USER_PROMPT_TEMPLATE["en"])

    response = await client.responses.parse(
        model="gpt-5.4-nano",
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_template.format(profile_json=profile.model_dump_json())},
        ],
        text_format=MedievalCV,
    )
    return {"cv": response.output_parsed}


# ---------------------------------------------------------------------------
# Graph
# ---------------------------------------------------------------------------

_builder = StateGraph(CVState)
_builder.add_node("analyze_profile", analyze_profile_node)
_builder.add_node("generate_cv", generate_cv_node)
_builder.set_entry_point("analyze_profile")
_builder.add_edge("analyze_profile", "generate_cv")
_builder.add_edge("generate_cv", END)

graph = _builder.compile()


# ---------------------------------------------------------------------------
# Public interface
# ---------------------------------------------------------------------------


async def run_cv_pipeline(linkedin_text: str, language: str = "en") -> MedievalCV:
    result = await graph.ainvoke(
        {"linkedin_text": linkedin_text, "language": language, "profile": None, "cv": None}
    )
    return result["cv"]
