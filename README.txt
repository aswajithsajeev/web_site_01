ALFEN AI — WEBSITE DEMO HANDOFF

Files
  index.html       Self-contained website (image and logo embedded)
  server.py        Python preview server and two-board job-feed proxy
  alfen-logo-transparent.png  Supplied logo with transparent background
  alfen-icon.png              Symbol used as the browser icon

Run locally
  Requires Python 3. Run: python3 server.py
  Open http://localhost:3000. Live jobs need an internet connection.
  The first job refresh runs in the background and can take some time. If a
  search says the feed is loading, try again after the first refresh finishes.
  Opening index.html directly will show the design but cannot load the job API.

Current scope and limitations
  * Live jobs come only from the Stripe and Reddit public Greenhouse boards.
    Confirm rights and provider terms before publishing. Indeed and Monster are
    not connected. Job postings may close or change between refreshes.
  * server.py refreshes every 24 hours only while the process remains alive.
    The cache is in memory and resets on restart. This is not a durable or
    monitored production scheduler; separate processes do not share a cache.
  * The skills percentage is a simple keyword overlap, not a suitability,
    eligibility or hiring-success prediction. It can overstate or understate fit.
  * CV data stays in the open browser page, but is not saved across reloads.
    Import is plain text only; no automatic PDF/DOCX parsing is provided.
  * Login, signup, paid plans, subscriptions, admin access, AI analysis,
    interview coaching and several other features are demos or concepts.
    No account system or protected admin page exists.

Public deployment is NOT production-ready
  Python's built-in http.server is a development server. Do not expose it as a
  production service. The hosting developer should use an appropriate production
  server/architecture, TLS, monitoring, privacy safeguards, source permissions,
  robust background jobs and persistent storage. Add real authentication and
  authorization before offering accounts or admin access. Assess security and
  privacy requirements and test the deployed environment before launch.
  Hosting account, domain, backend integrations and credentials are not included.

Demo activity counters
  The homepage shows a clearly labelled client-side demo counter: 300 subscribed
  members, 459 hired through ALFEN AI and a rotating “1+ subscribed now” ticker.
  Values increase during demo use and are stored only in the visitor’s browser
  localStorage. They are simulated, not real analytics or backend metrics.

Testing completed in the local preview
  Desktop home/branding, live CV preview, live job search and skills overlap,
  empty results, plans, sign-up demo, mobile navigation, text CV import, clear,
  and return-to-home navigation, plus homepage demo counters and mobile layout. No uncaught page errors during these tests.
  This is functional smoke testing, not an independent security assessment,
  accessibility audit, load test or production certification.
