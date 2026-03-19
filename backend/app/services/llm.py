import json
import os

from openai import AsyncOpenAI

from app.models import MedievalCV, ProfileData

client = AsyncOpenAI(api_key=os.environ["OPENAI_API_KEY"])


async def analyze_profile(text: str) -> ProfileData:
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.2,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a LinkedIn profile analyzer. Extract structured data. "
                    "Respond ONLY with valid JSON, no markdown, no explanation. "
                    "Schema: { name_guess, role, years_exp, industry, "
                    "top_skills, key_achievements, personality_traits, origin_hint }"
                ),
            },
            {"role": "user", "content": text},
        ],
    )

    raw = response.choices[0].message.content
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"LLM did not return valid JSON: {e}\nRaw: {raw}") from e

    return ProfileData(**data)


async def generate_medieval_cv(profile: ProfileData) -> MedievalCV:
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.9,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a 15th century scribe from the Jagiellonian Kingdom of Poland. "
                    "You write formal documents in archaic English. "
                    "Use: hath, doth, forsooth, verily, thusly, prithee. "
                    "Map: industry→guild, skills→craft, employer→liege, company→realm. "
                    "Tone: formal and solemn, but with dry ironic wit — essential for virality. "
                    "Respond ONLY with valid JSON, no markdown. "
                    "Schema: { name, title, sections: [{heading, body}], colophon }"
                ),
            },
            {"role": "user", "content": profile.model_dump_json()},
        ],
    )

    raw = response.choices[0].message.content
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"LLM did not return valid JSON: {e}\nRaw: {raw}") from e

    return MedievalCV(**data)
