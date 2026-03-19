import type { MedievalCV } from '../types'

interface OutputPanelProps {
  cv: MedievalCV | null
  loading: boolean
  error: string | null
}

export function OutputPanel({ cv, loading, error }: OutputPanelProps) {
  return (
    <div className="panel output-panel">
      <div className="output-panel__header">
        <div>
          <h1 className="output-panel__title">Curriculum Vitæ</h1>
          <p className="output-panel__edition">XVth Century Edition</p>
        </div>
      </div>

      <div className="output-panel__parchment">
        {loading && (
          <>
            <p className="parchment__subtitle">The scribe is at work…</p>
          </>
        )}

        {error && !loading && (
          <p className="parchment__section-body" style={{ color: 'var(--color-error, #b00)' }}>
            {error}
          </p>
        )}

        {!cv && !loading && !error && (
          <>
            <h2 className="parchment__name">How to use Scriptorium</h2>
            <div className="parchment__divider">❖ ❖ ❖</div>
            <div className="parchment__section">
              <h3 className="parchment__section-title">1. Open LinkedIn</h3>
              <p className="parchment__section-body">
                Navigate to your LinkedIn profile and open the <em>About</em> section.
              </p>
            </div>
            <div className="parchment__section">
              <h3 className="parchment__section-title">2. Copy your About text</h3>
              <p className="parchment__section-body">
                Select all the text from your About section (20–3000 characters) and copy it.
              </p>
            </div>
            <div className="parchment__section">
              <h3 className="parchment__section-title">3. Paste &amp; Transcribe</h3>
              <p className="parchment__section-body">
                Paste the text into the panel on the left, then press{' '}
                <strong>Commence Transcription 🪶</strong> and await your medieval chronicle.
              </p>
            </div>
          </>
        )}

        {cv && !loading && (
          <>
            <h2 className="parchment__name">{cv.name}</h2>
            <p className="parchment__subtitle">{cv.title}</p>
            <div className="parchment__divider">❖ ❖ ❖</div>

            {cv.sections.map((section, i) => (
              <div key={i} className="parchment__section">
                <h3 className="parchment__section-title">{i + 1}. {section.heading}</h3>
                <p className="parchment__section-body">{section.body}</p>
              </div>
            ))}

            <p className="parchment__by">by</p>
            <p className="parchment__sigil">{cv.colophon}</p>
          </>
        )}
      </div>

      <div className="output-panel__actions">
        <button className="action-btn action-btn--outline">🔗 Copy Link</button>
        <button className="action-btn action-btn--outline">⬇ Download as Image</button>
        <button className="action-btn action-btn--primary">Share on LinkedIn</button>
      </div>
    </div>
  )
}
