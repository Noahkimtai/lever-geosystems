import { Link, useLocation } from 'react-router-dom'
import LeverMark from './LeverMark'

function Header() {
  const { pathname } = useLocation()
  const isHome = pathname === '/'

  return (
    <header className="site-header">
      <Link className="brand" to="/">
        <LeverMark className="brand-mark" />
        <span className="brand-text">
          Lever
          <br />
          Geosystems
        </span>
      </Link>
      <nav aria-label="Primary">
        <ol>
          <li>
            <Link to="/blog">Blog</Link>
          </li>
        </ol>
      </nav>
      {isHome ? (
        <a className="btn btn-accent header-cta" href="#contact">
          Get in touch
        </a>
      ) : (
        <a className="btn btn-accent header-cta" href="/#contact">
          Get in touch
        </a>
      )}
    </header>
  )
}

export default Header
