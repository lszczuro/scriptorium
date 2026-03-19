import type { MedievalCV } from "../types";

export async function generateCV(linkedinText: string, cvLanguage: "en" | "pl" = "en"): Promise<MedievalCV> {
  const response = await fetch(`${import.meta.env.VITE_API_URL}/api/cv/generate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ linkedin_text: linkedinText, cv_language: cvLanguage }),
  });

  if (!response.ok) {
    if (response.status === 429) {
      throw new Error("Zbyt wiele requestów. Spróbuj za chwilę.");
    }
    if (response.status === 422) {
      const body = await response.json();
      throw new Error(body.message ?? body.detail ?? "Błąd walidacji.");
    }
    throw new Error("Coś poszło nie tak. Spróbuj ponownie.");
  }

  return response.json() as Promise<MedievalCV>;
}
