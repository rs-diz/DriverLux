ICONS = {
    "insured": '<path d="M3 17v-3l2-4h8M3 14h8m-6 3h8M5 17v2m6-2v2M6 15.5h.01M18 4l4 1.5v4c0 2.4-1.5 4.3-4 5.5-2.5-1.2-4-3.1-4-5.5v-4L18 4Z"/><path d="m16.6 9 1 1 2-2"/>',
    "guard": '<circle cx="12" cy="7" r="3"/><path d="M5 21v-3a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v3H5Zm5-8 2 3 2-3m-2 3v5M9 7h6"/>',
    "policy": '<path d="M6 3h9l4 4v14H6V3Zm9 0v5h4M9 16h7m-7 2.5h5"/><path d="M12.5 9 15 10v1.6c0 1.25-1 2.2-2.5 2.8-1.5-.6-2.5-1.55-2.5-2.8V10l2.5-1Z"/>',
    "chauffeur": '<path d="M8 8 7 4l5-1 5 1-1 4H8Zm0 0v1a4 4 0 0 0 8 0V8M5 21v-3a4 4 0 0 1 4-4h6a4 4 0 0 1 4 4v3H5Zm5-7 2 3 2-3m-2 3v4"/>',
    "pin": '<path d="M19 10c0 5-7 10-7 10S5 15 5 10a7 7 0 0 1 14 0Z"/><circle cx="12" cy="10" r="2.2"/>',
    "phone": '<path d="m7 4 3 4-2 2c1.5 2.7 3.3 4.5 6 6l2-2 4 3v2c0 .7-.6 1.3-1.3 1.3A15.5 15.5 0 0 1 3.7 5.3C3.7 4.6 4.3 4 5 4h2Z"/>',
    "MAX": '<path d="M20.7 11.8a8.7 8.7 0 0 1-8.7 8.7c-1 0-1.9-.16-2.8-.48l-3.7 1.2.46-3.6a8.7 8.7 0 1 1 14.74-5.82Z"/><path d="M8 11.8a4 4 0 1 1 4 4l-2 .72.26-1.17a4 4 0 0 1-2.26-3.55Z"/>',
    "Telegram": '<path d="m3.5 10.2 16.7-6.5-3 16.6-5.3-4-2.7 2.4.4-4.8 7.1-6.7-8.8 5.3-4.4-2.3Z"/>',
    "WhatsApp": '<path d="M20.6 12a8.6 8.6 0 0 1-12.8 7.5l-4.3 1.1 1.15-4.15A8.6 8.6 0 1 1 20.6 12Z"/><path d="m9.2 8.3 1.2 1.9-.8 1a6.8 6.8 0 0 0 3.3 3.2l.9-.9 2 1.1c-.2 1.5-1.3 2-2.7 1.65-2.8-.72-5-2.9-5.64-5.55-.28-1.18.32-2.15 1.74-2.4Z"/>',
    "VK": '<path d="M3 7.5h3.1c.45 3.3 1.9 5.5 3.9 6.5V7.5h3v4.2c1.8-.35 3.6-2.4 4.3-4.2h3c-.55 2-2 4-3.9 5.1 1.8.9 3.4 2.65 4.3 4.9h-3.3a6 6 0 0 0-4.4-3.6v3.6h-1.3C6 17.5 3.6 13.55 3 7.5Z"/>',
}


def icon(name):
    return (
        '<svg class="line-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round" '
        f'aria-hidden="true" focusable="false">{ICONS[name]}</svg>'
    )


def grille():
    return """<svg class="grille decorative" viewBox="0 0 640 256" fill="none"
      aria-hidden="true" focusable="false">
      <g class="grille-body" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
        <path d="M29 101c27-9 52-17 71-40l28-31c9-10 22-16 36-17 98-8 215-8 313 0 14 1 27 7 36 17l28 31c19 23 44 31 71 40M13 186c42 25 94 42 150 47 101 9 213 9 314 0 56-5 108-22 150-47"/>
        <path d="M126 82c124-23 264-23 388 0l-16 77c-5 27-24 42-49 46-85 13-173 13-258 0-25-4-44-19-49-46l-16-77Z"/>
        <path d="M188 83l15 117m23-122 12 128m25-131 8 134m28-135 3 137m36-137-3 137m39-136-8 134m44-131-12 128m50-123-15 117"/>
        <path d="M23 117c37-5 68-11 95-22l7 33c-38 19-70 20-100 12l-2-23Zm594 0c-37-5-68-11-95-22l-7 33c38 19 70 20 100 12l2-23Z"/>
        <path d="M35 176c23 2 49 6 81 12m489-12c-23 2-49 6-81 12"/>
      </g>
      <path class="grille-light" pathLength="1" stroke="currentColor" stroke-linecap="round"
        d="M25 128c37-1 70-13 100-26 120-27 270-27 390 0 30 13 63 25 100 26"/>
    </svg>"""
