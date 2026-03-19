export function OutputPanel() {
  return (
    <div className="panel output-panel">
      <div className="output-panel__header">
        <div>
          <h1 className="output-panel__title">Curriculum Vitæ</h1>
          <p className="output-panel__edition">XVth Century Edition</p>
        </div>
      </div>

      <div className="output-panel__parchment">
        <h2 className="parchment__name">Master Johann of the Digital Crafts</h2>
        <p className="parchment__subtitle">Guild-Certified Artificer of Distributed Scrolls</p>
        <div className="parchment__divider">❖ ❖ ❖</div>

        <div className="parchment__section">
          <h3 className="parchment__section-title">1. Of His Learned Craft</h3>
          <p className="parchment__section-body">
            Verily, Master Johann hath mastered the arcane arts of distributed
            architectures, forsooth commanding eight enchanted cloud realms
            with uncommon precision…
          </p>
        </div>

        <div className="parchment__section">
          <h3 className="parchment__section-title">2. Chronicles of Deeds</h3>
          <p className="parchment__section-body">
            In the year of our Lord two-thousand-and-seventeen, he did join the
            noble Guild of FinTech in Warsaw, wheresopon he hath shepherded
            junior artificers toward the light of clean code.
          </p>
        </div>

        <div className="parchment__section">
          <h3 className="parchment__section-title">3. Virtues &amp; Disposition</h3>
          <p className="parchment__section-body">
            Thouly possessed of uncommon patience and verily notorious for
            arriving punctually to all guild councils — a virtue most rare among
            artificers of his station…
          </p>
        </div>

        <p className="parchment__by">by</p>
        <p className="parchment__sigil">Scriptum est · Anno Domini MMXXV · Sub sigillo Scriptorii</p>
      </div>

      <div className="output-panel__actions">
        <button className="action-btn action-btn--outline">🔗 Copy Link</button>
        <button className="action-btn action-btn--outline">⬇ Download as Image</button>
        <button className="action-btn action-btn--primary">Share on LinkedIn</button>
      </div>
    </div>
  )
}
