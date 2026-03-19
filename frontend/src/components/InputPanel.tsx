import { useState } from 'react'

interface InputPanelProps {
  onSubmit: (text: string, language: "en" | "pl") => void
  isLoading: boolean
}

export function InputPanel({ onSubmit, isLoading }: InputPanelProps) {
  const [text, setText] = useState('')
  const [language, setLanguage] = useState<"en" | "pl">('en')

  return (
    <div className="panel input-panel">
      <h1 className="input-panel__title">Transform Your Professional Chronicle</h1>
      <p className="input-panel__subtitle">
        Paste the essence of your LinkedIn About for a medieval transcription.
      </p>
      <textarea
        className="input-panel__textarea"
        placeholder="I'm a software engineer with 8 years of experience building distributed systems at scale..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        disabled={isLoading}
      />
      <div className="input-panel__language">
        <span className="input-panel__language-label">CV language:</span>
        <div className="input-panel__language-buttons">
          {(['en', 'pl'] as const).map((lang) => (
            <button
              key={lang}
              type="button"
              className={`lang-btn${language === lang ? ' lang-btn--active' : ''}`}
              onClick={() => setLanguage(lang)}
              disabled={isLoading}
            >
              {lang === 'en' ? 'English' : 'Polski'}
            </button>
          ))}
        </div>
      </div>
      <button
        className="input-panel__button"
        onClick={() => onSubmit(text, language)}
        disabled={isLoading}
      >
        {isLoading ? 'Transcribing…' : 'Commence Transcription 🪶'}
      </button>
    </div>
  )
}
