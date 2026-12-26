import { Fragment } from 'react'

const STEPS = [
  { n: '01', title: 'Service engagement', body: 'Survey, design, mapping, or analysis delivered for a paying client.' },
  { n: '02', title: 'Tooling extracted', body: 'Repeatable steps become scripts, templates, and pipeline components.' },
  { n: '03', title: 'Platform compounds', body: 'Tooling is hardened into the shared technology platform, firm-wide.' },
  { n: '04', title: 'Faster next time', body: 'Lower delivery cost and shorter turnaround, reinvested into margin or price.' },
]

const ROWS = [
  { dim: 'Accountability', split: 'Services firm and software vendor point at each other', lever: 'One partner, one point of contact' },
  { dim: 'Improvement loop', split: 'Field feedback reaches tooling secondhand, if at all', lever: 'Field crews and toolmakers are the same organization' },
  { dim: 'Data ownership', split: 'Often locked into a vendor’s proprietary format', lever: 'Delivered in open, client-owned formats' },
  { dim: 'Cost trend over time', split: 'Flat — each project re-pays the same overhead', lever: 'Declining — automation absorbs repeatable work' },
]

function Model() {
  return (
    <section id="model" className="section">
      <span className="sheet-label mono">The model</span>
      <h2>A flywheel, not two business lines</h2>
      <p className="lede">
        Every engagement runs twice: once as billable delivery for the client, and once as an
        input to our own tooling. Over time the tools absorb more of the repeatable work — an
        advantage only available to a firm that does both the fieldwork and the software itself.
      </p>

      <div className="flow">
        {STEPS.map((step, i) => (
          <Fragment key={step.n}>
            <div className="step">
              <span className="n mono">{step.n}</span>
              <strong>{step.title}</strong>
              <p>{step.body}</p>
            </div>
            {i < STEPS.length - 1 && (
              <div className="arrow" aria-hidden="true">
                &rarr;
              </div>
            )}
          </Fragment>
        ))}
      </div>

      <div className="tablewrap">
        <table>
          <thead>
            <tr>
              <th>Dimension</th>
              <th>Traditional split model</th>
              <th>Lever model</th>
            </tr>
          </thead>
          <tbody>
            {ROWS.map((row) => (
              <tr key={row.dim}>
                <td>{row.dim}</td>
                <td className="neg">{row.split}</td>
                <td className="pos">{row.lever}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  )
}

export default Model
