export interface ProfileData {
  name_guess: string | null
  role: string
  years_exp: number | null
  industry: string
  top_skills: string[]
  key_achievements: string[]
  personality_traits: string[]
  origin_hint: string | null
}

export interface MedievalCV {
  name: string
  title: string
  sections: Array<{ heading: string; body: string }>
  colophon: string
}
