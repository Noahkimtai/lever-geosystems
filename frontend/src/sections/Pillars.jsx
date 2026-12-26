const PILLARS = [
  {
    tag: 'Pillar — Geospatial',
    title: 'Geospatial',
    body: 'The ground truth layer. Precise measurement and representation of land, assets, and terrain.',
    items: [
      'Cadastral, topographic & construction survey',
      'GNSS and control network establishment',
      'Drone, LiDAR & photogrammetric mapping',
      'Remote sensing & change detection',
      'GIS data management & spatial analysis',
    ],
  },
  {
    tag: 'Pillar — Engineering',
    title: 'Engineering',
    alt: true,
    body: 'Judgment applied to the data. Design and technical oversight grounded in accurate spatial inputs.',
    items: [
      'Land development & site engineering',
      'Infrastructure & utility design support',
      'Technical due diligence & feasibility studies',
      'QA/QC and as-built verification',
      'Construction-phase technical support',
    ],
  },
  {
    tag: 'Pillar — Technology',
    title: 'Technology',
    body: 'The leverage layer. Software, data, and AI work that make the other two pillars faster and more consistent.',
    items: [
      'Software engineering — field apps & client platforms',
      'Data engineering — pipelines & systems integration',
      'Data science & AI — classification, prediction, anomaly detection',
      'GIS platforms & client-facing dashboards',
      'Cloud infrastructure for spatial data',
    ],
  },
]

function Pillars() {
  return (
    <section id="pillars" className="section">
      <span className="sheet-label mono">Service pillars</span>
      <h2>Three disciplines. One team.</h2>
      <p className="lede">
        Staffed as one team by design — a tool built for a survey crew is shaped by someone who
        has stood in the field running it.
      </p>
      <div className="grid-3">
        {PILLARS.map((pillar) => (
          <div className={`card${pillar.alt ? ' alt' : ''}`} key={pillar.title}>
            <span className="tag mono">{pillar.tag}</span>
            <h3>{pillar.title}</h3>
            <p>{pillar.body}</p>
            <ul>
              {pillar.items.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    </section>
  )
}

export default Pillars
