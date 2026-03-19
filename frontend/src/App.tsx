import { useState } from 'react'
import { InputPanel } from './components/InputPanel'
import { OutputPanel } from './components/OutputPanel'
import { generateCV } from './api/api'
import type { MedievalCV } from './types'
import './App.css'

function App() {
  const [cv, setCv] = useState<MedievalCV | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  async function handleSubmit(linkedinText: string, language: "en" | "pl") {
    setLoading(true)
    setError(null)
    try {
      const result = await generateCV(linkedinText, language)
      setCv(result)
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Coś poszło nie tak.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-layout">
      <InputPanel onSubmit={handleSubmit} isLoading={loading} />
      <OutputPanel cv={cv} loading={loading} error={error} />
    </div>
  )
}

export default App
