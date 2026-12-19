# SuperintelligenceNDA

## Mode C review proposal

The local review adds a standalone International Worldwide Superintelligence Non-Disclosure & Cross-Border Intellectual Property Protection Agreement, with 18 articles and an 18-entry Exhibit C. Open `/ mode=international` for its preview. `mode-c.js` owns its particulars, text, regime schedule and independent SHA-256 digest. U.S. contract generators and payment backend remain separate.

Mode C requires international particulars instead of a U.S. domicile state. It uses an agreed non-U.S. governing law and seat, preserves mandatory-law exceptions and requires both parties' actual assent. Exhibit C is a reference schedule, not simultaneous adoption of 18 governing laws. Neither payment, a selected provider, a hash nor a service credential executes this agreement. Obtain transaction-specific legal review before use.

New order snapshots include the standalone international draft followed by the existing 51 U.S. templates. Existing paid snapshots and the $275 checkout configuration are unchanged. Mode C's TXT export uses the existing fresh server verification and revocation gate. Localhost checkout is disabled for review; no production deployment or pull request is part of this preview.

Run `node payments/mode-c.test.mjs` and `node payments/static-assets.test.mjs` in addition to the existing payment, frontend, export-lock, copy-lock, document-format and per-user suites.

Website and document generator for a master 50-state omnibus NDA and 50 individual state templates, with a selectable AI-provider matrix and verified Stripe document delivery.

- [Website](https://www.superintelligencenda.com/)
- [Payment, delivery, configuration, and test documentation](payments/README.md)

## Repository resources

| Resource | Purpose |
| --- | --- |
| [LICENSE](LICENSE) | Proprietary rights notice for original project materials |
| [LEGAL.md](LEGAL.md) | Legal scope, document execution, purchases, and permissions |
| [INTELLECTUAL_PROPERTY.md](INTELLECTUAL_PROPERTY.md) | Copyright, reuse, and ownership boundaries |
| [TRADEMARKS.md](TRADEMARKS.md) | Project branding and third-party attribution |
| [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) | Browser libraries, fonts, and upstream licenses |
| [SECURITY.md](SECURITY.md) | Private vulnerability reporting and delivery process |
| [AGENTS.md](AGENTS.md) | Repository instructions for automated coding agents |

## Project layout

- index.html: website markup, page styles, and the Content-Security-Policy.
- app.js: the page's main script: provider matrix, document generators, and checkout.
- mode-c.js: Mode C international agreement.
- assets/site.css: compiled Tailwind CSS, built from styles/tailwind.css and tailwind.config.js.
- assets/vendor/jspdf-4.2.1.umd.min.js: self-hosted jsPDF for paid PDF downloads.
- payments/worker.mjs and payments/schema.sql: payment verification and saved-document API.
- payments/document-pdf.mjs: browser-side PDF generation (published with the website).
- payments/*.test.mjs: payment, export, document-format, copy-control, and script-policy checks.

## Styling and script policy

The page's styles come from Tailwind CSS 3.4.17, compiled once into `assets/site.css`. The page no longer runs Tailwind's in-browser compiler from cdn.tailwindcss.com. After adding or changing Tailwind classes in index.html, app.js or mode-c.js, rebuild the stylesheet and commit it:

    npm ci
    npm run build:css

`tailwind.config.js` holds the site theme (fonts and the parchment and obsidian colors). `styles/tailwind.css` is the build input. Neither file is published. The pull-request check fails if `assets/site.css` is out of date.

index.html carries a Content-Security-Policy that lets scripts run only from this site's own files. Inline `<script>` blocks, inline event handlers such as `onclick=`, and scripts from other hosts are blocked. Put new code in app.js. Read the browser script policy in SECURITY.md before adding any outside resource. `node payments/static-assets.test.mjs` checks the policy, the Font Awesome integrity hash, the self-hosted jsPDF copy, and that every file the page loads is published.

## Access and execution

Original project materials are proprietary; third-party components retain their licenses. Payment grants the document access implemented by the service and does not establish any AI provider's signature or assent. Customer rights remain subject to applicable purchase terms and separate agreements. Public previews contain document text; export controls are not a complete content paywall. See LEGAL.md for details.

## Per-user intake

Public intake starts with blank identity fields. Each user's name, commercial brand, contact email, and primary domicile populate the master contract and all 50 individual state templates. Signature blocks use that user's name; no founder name or signature is inserted by default. Enter a name before choosing Auto-Sign, or draw a signature. Existing paid document snapshots remain unchanged.

Run `node payments/per-user.test.mjs` to check blank intake, two separate user identities across all 51 templates, cleared fields, Auto-Sign's name requirement, and frontend JavaScript syntax.

Section 03 (Per-User NDA Requirements) requires a full legal name or legal entity, valid contact email, and primary domicile state before a new checkout can create an order. Brand/domain portfolio remains optional. The per-user test also checks checkout rejection for incomplete details and successful continuation with optional brand details blank.
