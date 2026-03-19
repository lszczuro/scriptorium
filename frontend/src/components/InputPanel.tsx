export function InputPanel() {
  return (
    <div className="panel input-panel">
      <h1 className="input-panel__title">Transform Your Professional Chronicle</h1>
      <p className="input-panel__subtitle">
        Paste the essence of your LinkedIn About for a medieval transcription.
      </p>
      <textarea
        className="input-panel__textarea"
        placeholder="I'm a software engineer with 8 years of experience building distributed systems at scale..."
      />
      <button className="input-panel__button">
        Commence Transcription 🪶
      </button>
    </div>
  )
}
