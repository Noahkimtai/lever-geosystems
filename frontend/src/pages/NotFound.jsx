import { Link } from 'react-router-dom'

function NotFound() {
  return (
    <section className="section">
      <span className="sheet-label mono">404</span>
      <h1>Page not found</h1>
      <p className="lede">
        <Link to="/">Back to the homepage</Link>
      </p>
    </section>
  )
}

export default NotFound
