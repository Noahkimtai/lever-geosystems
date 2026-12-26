import LeverMark from './LeverMark'

function Footer() {
  return (
    <footer className="site-footer">
      <div className="footer-brand">
        <LeverMark className="brand-mark" />
        <div>
          <span className="brand-text">
            Lever
            <br />
            Geosystems
          </span>
          <p className="footer-tagline mono">Technology &middot; Engineering &middot; Geospatial</p>
        </div>
      </div>
      <p className="footer-copy mono">&copy; 2026 Lever Geosystems. All rights reserved.</p>
    </footer>
  )
}

export default Footer
