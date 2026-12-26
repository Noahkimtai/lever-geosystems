function LeverMark({ className }) {
  return (
    <svg className={className} viewBox="0 0 248 240" aria-hidden="true">
      <g transform="translate(0,14)">
        <line x1="24" y1="204" x2="224" y2="204" stroke="var(--line-strong)" strokeWidth="7" strokeLinecap="round" />
        <path d="M96,154 L118,204 L74,204 Z" fill="var(--ink)" />
        <line x1="40" y1="196" x2="202" y2="74" stroke="var(--accent)" strokeWidth="18" strokeLinecap="round" />
        <circle cx="202" cy="40" r="34" fill="var(--accent-2)" />
        <g fill="none" stroke="var(--surface)" strokeWidth="3" strokeLinecap="round">
          <line x1="168" y1="40" x2="236" y2="40" />
          <ellipse cx="202" cy="40" rx="13" ry="34" />
        </g>
      </g>
    </svg>
  )
}

export default LeverMark
