function SurveyPoint({ color = 'var(--accent-2)' }) {
  return (
    <svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true">
      <path d="M9 2 L16 15 H2 Z" fill="none" stroke={color} strokeWidth="1.4" />
      <circle cx="9" cy="10.5" r="1.3" fill={color} />
    </svg>
  )
}

export default SurveyPoint
