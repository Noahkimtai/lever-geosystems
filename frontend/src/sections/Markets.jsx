const MARKETS = [
  { n: '01', sector: 'Land development & real estate', need: 'Cadastral survey, topographic mapping, site feasibility and layout support' },
  { n: '02', sector: 'Infrastructure & public works', need: 'Control survey, utility mapping, as-built verification, design coordination' },
  { n: '03', sector: 'Natural resources', need: 'Mining volumetrics, agricultural land assessment, forestry inventory mapping' },
  { n: '04', sector: 'Environment & conservation', need: 'Change detection, land-use monitoring, environmental baseline mapping' },
  { n: '05', sector: 'Utilities & energy', need: 'Asset mapping, right-of-way survey, corridor and route planning support' },
]

function Markets() {
  return (
    <section id="markets" className="section">
      <span className="sheet-label mono">Markets served</span>
      <h2>Full-spectrum coverage</h2>
      <p className="lede">
        The underlying discipline is the same across every sector below: capture accurate
        spatial data, apply engineering judgment, and make both available through tools the
        client keeps using after the project closes.
      </p>
      <div className="grid-markets">
        {MARKETS.map((market) => (
          <div className="market" key={market.n}>
            <span className="n mono">{market.n}</span>
            <strong>{market.sector}</strong>
            <p>{market.need}</p>
          </div>
        ))}
      </div>
    </section>
  )
}

export default Markets
