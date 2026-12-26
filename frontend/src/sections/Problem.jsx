import SurveyPoint from '../components/SurveyPoint'

const PAIN_POINTS = [
  {
    title: 'Field data stalls before it’s useful.',
    body: 'Drone imagery, LiDAR scans, GNSS points, and borehole logs sit unprocessed for weeks, reformatted by hand between a field tablet and a drawing package.',
  },
  {
    title: 'Software is built for a demo, not a job site.',
    body: 'General-purpose platforms optimize for the broadest customer, not the workflow a given crew or design team runs every day.',
  },
  {
    title: 'Service firms and software vendors don’t talk to each other.',
    body: 'The people who understand what breaks in the field rarely write the tools meant to fix it — so improvement cycles are slow and secondhand.',
  },
  {
    title: 'The cost lands on the client.',
    body: 'Redundant data capture, delayed deliverables, and decisions made against stale maps — all symptoms of too many disconnected handoffs.',
  },
]

function Problem() {
  return (
    <section id="problem" className="section">
      <span className="sheet-label mono">The problem</span>
      <h2>Two incomplete options</h2>
      <p className="lede">
        Most organizations that need geospatial or engineering work done face a choice between
        a services firm that delivers a report and disappears, or software that still requires
        in-house expertise to configure and interpret. Neither closes the loop between
        collecting data about the physical world and acting on it with confidence.
      </p>
      <ul className="marklist">
        {PAIN_POINTS.map((point) => (
          <li key={point.title}>
            <SurveyPoint />
            <span>
              <span className="t">{point.title}</span>
              <span className="d">{point.body}</span>
            </span>
          </li>
        ))}
      </ul>
    </section>
  )
}

export default Problem
