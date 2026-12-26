import SurveyPoint from '../components/SurveyPoint'

const TAGS = [
  { label: 'Field-tested', color: 'var(--accent-2)' },
  { label: 'Single point of accountability', color: 'var(--accent)' },
  { label: 'Open data, no lock-in', color: 'var(--accent-2)' },
  { label: 'Compounding speed', color: 'var(--accent)' },
]

const REASONS = [
  {
    title: 'Field-tested, not lab-built.',
    body: 'Every tool we ship has already run on a paid engagement before a client sees it — shaped by the constraints of an actual job, not a roadmap meeting.',
  },
  {
    title: 'One accountable partner.',
    body: 'No handoff between a surveyor, a software vendor, and a design engineer who have never spoken to each other — one team carries the work end to end.',
  },
  {
    title: 'Client-owned data, by default.',
    body: 'Deliverables are provided in open, portable formats — a client can always leave, which is exactly why they tend to stay.',
  },
  {
    title: 'Gets faster with every project.',
    body: 'Services fund the tooling and the tooling accelerates the services, so delivery speed and margin both improve with scale.',
  },
]

function WhyLever() {
  return (
    <section id="why" className="section">
      <span className="sheet-label mono">Why lever</span>
      <h2>What the combined model makes possible</h2>

      <div className="legend-strip mono">
        {TAGS.map((tag) => (
          <span key={tag.label}>
            <i style={{ background: tag.color }} />
            {tag.label}
          </span>
        ))}
      </div>

      <ul className="marklist">
        {REASONS.map((reason) => (
          <li key={reason.title}>
            <SurveyPoint color="var(--accent)" />
            <span>
              <span className="t">{reason.title}</span>
              <span className="d">{reason.body}</span>
            </span>
          </li>
        ))}
      </ul>
    </section>
  )
}

export default WhyLever
