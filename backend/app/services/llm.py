from openai import AsyncOpenAI
from app.models import ProfileData, MedievalCV

client = AsyncOpenAI()


async def transform_to_medieval(profile: ProfileData) -> MedievalCV:
    prompt = f"""Transform the following professional CV data into a medieval-style CV.
Map each field to its medieval equivalent:
- name -> herald_name (add "Sir/Lady" prefix)
- title -> noble_title (rephrase as medieval noble title)
- summary -> sworn_oath (rewrite as a medieval oath)
- skills -> mastered_arts (rephrase as medieval crafts/arts)
- experience -> chronicles (rewrite as medieval chronicles/deeds)
- education -> scholarly_pursuits (rewrite as scholarly pursuits at medieval institutions)
- languages -> tongues (keep language names, rephrase descriptions)

CV Data:
{profile.model_dump_json(indent=2)}

Respond with valid JSON matching the MedievalCV schema exactly."""

    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": "You are a medieval scribe who transforms modern CVs into medieval-style documents. Always respond with valid JSON.",
            },
            {"role": "user", "content": prompt},
        ],
    )

    import json
    data = json.loads(response.choices[0].message.content)
    return MedievalCV(**data)
