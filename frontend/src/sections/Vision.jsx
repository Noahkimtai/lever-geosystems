const ENGAGEMENTS = [
  'Project-based services',
  'Retained technical partner',
  'Tool & platform access',
  'Build-operate',
]

function Vision() {
  return (
    <section id="contact" className="section vision">
      <span className="sheet-label mono">Vision</span>
      <p className="vision-statement">
        The default partner for turning the physical world into decision-ready data.
      </p>
      <p className="lede">
        Measure the world accurately, apply engineering judgment to it, and keep it usable long
        after the first deliverable ships. That is the whole loop Lever Geosystems is built to
        own — and it compounds with every project we take on.
      </p>

      <div className="engagement-pills mono">
        {ENGAGEMENTS.map((label) => (
          <span key={label}>{label}</span>
        ))}
      </div>

      <div className="cta-block">
        <h2 className="cta-heading">Let&rsquo;s talk about your next project.</h2>
        <a className="btn btn-accent" href="mailto:hello@levergeosystems.com">
          hello@levergeosystems.com
        </a>
      </div>
    </section>
  )
}

export default Vision
