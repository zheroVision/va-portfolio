#!/usr/bin/env python3
"""Build the Ronel Flamengco portfolio site."""
import json
import os

from content_data import (
    ICONS, PROJECTS, PROJECT_CATEGORIES, SERVICES, SKILL_GROUPS, WORK_STEPS,
    TOOL_GROUPS, icon as _base_icon,
)

ROOT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "ronel.flamengco.va@gmail.com"
RESUME = "assets/resume/Ronel_Flamengco_Resume.pdf"

NAV = [
    ("about.html", "About", "about"),
    ("skills.html", "Skills", "skills"),
    ("services.html", "Services", "services"),
    ("portfolio.html", "Portfolio", "portfolio"),
    ("experience.html", "Experience", "experience"),
    ("education.html", "Education", "education"),
    ("contact.html", "Contact", "contact"),
]


def icon(name, cls=""):
    if name == "c":
        body = '<text x="12" y="17.5" text-anchor="middle" font-family="Georgia, serif" font-size="16" font-weight="700" fill="currentColor" stroke="none">C</text>'
    else:
        body = ICONS.get(name, ICONS["document"])
    klass = f' class="{cls}"' if cls else ""
    return (f'<svg{klass} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{body}</svg>')


def tool_icon(key):
    if key == "c":
        return icon("c")
    if key == "spreadsheet":
        return icon("grid")
    return icon(key if key in ICONS else "document")


def arrow(cls=""):
    return icon("arrow", cls)


# ------------------------------------------------------------------ shell
def header(active):
    links = []
    for href, label, key in NAV:
        current = ' class="is-active" aria-current="page"' if key == active else ""
        links.append(f'<a href="{href}"{current}>{label}</a>')
    links = "".join(links)

    mobile = []
    for href, label, key in NAV:
        current = ' class="is-active" aria-current="page"' if key == active else ""
        mobile.append(f'<a href="{href}"{current}>{label}</a>')

    return f'''
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="logo" href="index.html" aria-label="Ronel Flamengco — home">
      <span class="logo__mark">RF</span>
      <span class="logo__text">
        <span class="logo__name">Ronel Flamengco</span>
        <span class="logo__role">Executive Virtual Assistant</span>
      </span>
    </a>
    <nav class="main-nav" aria-label="Primary">{links}</nav>
    <a class="btn btn--teal btn--sm header-cta" href="contact.html#contact-form">Start a conversation</a>
    <button class="nav-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu">
  {"".join(mobile)}
  <a class="btn btn--charcoal" href="contact.html#contact-form">Start a conversation</a>
  <p class="menu-note">Part-time · Remote · US time zones</p>
</div>'''


def footer():
    return f'''
<footer class="site-footer">
  <div class="container">
    <div class="footer__grid">
      <div class="footer__brand">
        <a class="footer__logo" href="index.html">
          <strong>Ronel Flamengco</strong>
          <span>Executive Virtual Assistant</span>
        </a>
        <p>Technology-driven administrative support, organised workflows and reliable execution — with an ICT teaching and Computer Science background.</p>
        <span class="footer__avail">Part-time · Remote · US time zones</span>
      </div>
      <div>
        <h4>Explore</h4>
        <ul class="footer__links">
          <li><a href="index.html">Home</a></li>
          <li><a href="about.html">About Me</a></li>
          <li><a href="skills.html">Skills and Expertise</a></li>
          <li><a href="services.html">Services</a></li>
        </ul>
      </div>
      <div>
        <h4>More</h4>
        <ul class="footer__links">
          <li><a href="portfolio.html">Portfolio and Work Samples</a></li>
          <li><a href="experience.html">Professional Experience</a></li>
          <li><a href="education.html">Education and Certifications</a></li>
          <li><a href="tools.html">Tools and Software</a></li>
        </ul>
      </div>
      <div class="footer__col--contact">
        <h4>Get in touch</h4>
        <ul class="footer__contact">
          <li>{icon("mail")}<span><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
          <li>{icon("globe")}<span>Remote · US time zones · mutually agreed hours</span></li>
          <li>{icon("download")}<span><a href="{RESUME}" download>Download résumé (PDF)</a></span></li>
        </ul>
        <a class="btn btn--light btn--sm" href="contact.html#contact-form">Start a conversation</a>
      </div>
    </div>
    <div class="footer__bottom">
      <p>© <span data-year>2026</span> Ronel Flamengco. All rights reserved.</p>
      <p class="footer__disclaimer">Portfolio projects are practice or learning exercises, clearly labelled. No client testimonials, previous paid VA engagements or business results are represented.</p>
      <div class="footer__bottom-links">
        <a href="{RESUME}" download>Résumé (PDF)</a>
        <a href="contact.html">Contact</a>
      </div>
    </div>
  </div>
</footer>'''


def page(title, description, active, content, extra_head=""):
    json_ld = f'''{{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Ronel Flamengco",
  "jobTitle": "Executive Virtual Assistant",
  "description": "ICT teacher and Computer Science graduate preparing to offer part-time, remote Executive Virtual Assistant support.",
  "email": "mailto:{EMAIL}",
  "knowsAbout": ["Executive Virtual Assistance", "Administrative Support", "Spreadsheet Management", "Document Preparation", "HTML", "CSS", "ICT Education"]
}}'''
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#f3f0ea">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:site_name" content="Ronel Flamengco — Executive Virtual Assistant">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/styles.css?v=palette3">
  <script src="assets/js/main.js?v=3" defer></script>
  <script type="application/ld+json">{json_ld}</script>
  {extra_head}
</head>
<body>
{header(active)}
<main id="main">
{content}
</main>
{footer()}
</body>
</html>'''


def page_hero(eyebrow, title, lead, meta=None):
    meta_html = ""
    if meta:
        items = "".join(f"<li>{m}</li>" for m in meta)
        meta_html = f'<ul class="page-hero__meta">{items}</ul>'
    return f'''
<section class="page-hero">
  <div class="container page-hero__inner">
    <ul class="breadcrumb">
      <li><a href="index.html">Home</a></li>
      <li>{eyebrow}</li>
    </ul>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
    {meta_html}
  </div>
</section>'''


def cta_band(title, body, primary_href, primary_label, secondary_href=None, secondary_label=None):
    secondary = ""
    if secondary_href:
        secondary = f'<a class="btn btn--outline-light" href="{secondary_href}">{secondary_label}</a>'
    return f'''
<section class="section section--tight">
  <div class="container">
    <div class="cta-band">
      <div>
        <p class="eyebrow">Let's talk</p>
        <h2>{title}</h2>
        <p>{body}</p>
      </div>
      <div class="cta-band__actions">
        <a class="btn btn--teal" href="{primary_href}">{primary_label}</a>
        {secondary}
      </div>
    </div>
  </div>
</section>'''


# ------------------------------------------------------------------ projects
def project_card(p):
    tags = "".join(f'<span class="tag">{t}</span>' for t in p["tools"][:3])
    return f'''
        <article class="project" data-project="{p["slug"]}" data-category="{p["category"]}">
          <div class="project__thumb">
            <img src="assets/img/portfolio/{p["image"]}" alt="{p["title"]} — practice project preview" width="800" height="500">
            <span class="project__badge">Practice project</span>
          </div>
          <div class="project__body">
            <div class="project__cat">{PROJECT_CATEGORIES[p["category"]]}</div>
            <h3>{p["title"]}</h3>
            <p>{p["summary"]}</p>
            <div class="project__foot">
              <div class="project__tools">{tags}</div>
              <button type="button" class="project__cta" data-project-open="{p["slug"]}">View details <span class="arrow" aria-hidden="true">→</span></button>
            </div>
          </div>
        </article>'''


def project_data_json(items):
    payload = {}
    for p in items:
        payload[p["slug"]] = {
            "title": p["title"],
            "category": PROJECT_CATEGORIES[p["category"]],
            "category_label": PROJECT_CATEGORIES[p["category"]],
            "purpose": p["purpose"],
            "description": p["description"],
            "note": p["note"],
            "tools": p["tools"],
            "skills": p["skills"],
            "image": p["image"],
        }
    return json.dumps(payload, ensure_ascii=False).replace("<", "\\u003c")


def portfolio_dialog(items):
    return f'''
<dialog id="project-dialog" aria-label="Project details">
  <div class="dialog__card">
    <button class="dialog__close" type="button" aria-label="Close project details">{icon("close")}</button>
    <div class="dialog__body" id="dialog-body"></div>
  </div>
</dialog>
<script type="application/json" id="project-data">{project_data_json(items)}</script>'''


def project_grid(items):
    return '<div class="projects" id="projects-grid">' + "".join(project_card(p) for p in items) + "</div>"


def filter_bar(items):
    counts = {"all": len(items)}
    for p in items:
        counts[p["category"]] = counts.get(p["category"], 0) + 1
    order = ["all"] + [k for k in PROJECT_CATEGORIES if k in counts]
    buttons = []
    for key in order:
        label = "All projects" if key == "all" else PROJECT_CATEGORIES[key]
        pressed = "true" if key == "all" else "false"
        buttons.append(
            f'<button type="button" class="filter-btn" data-filter="{key}" aria-pressed="{pressed}">'
            f'{label} <span class="count">({counts[key]})</span></button>'
        )
    return ('<div class="filter-bar" data-filters role="group" aria-label="Filter projects by category">'
            + "".join(buttons) + "</div>"
            + '<p class="filter-status" id="filter-status" role="status">Showing all ' + str(len(items)) + ' practice projects.</p>')


# ------------------------------------------------------------------ home
def home():
    focus_cards = f'''
        <article class="card">
          <div class="card__icon">{icon("users")}</div>
          <h3>Administrative support</h3>
          <p>Document preparation, email, calendars, research, reports and file organisation — handled in the background so your attention stays where it matters.</p>
          <a class="card__link" href="services.html">Explore services {arrow()}</a>
        </article>
        <article class="card">
          <div class="card__icon">{icon("grid")}</div>
          <h3>Digital systems</h3>
          <p>Spreadsheets, templates and file structures that make information easier to find, update and hand over — not just stored.</p>
          <a class="card__link" href="services.html">See support areas {arrow()}</a>
        </article>
        <article class="card">
          <div class="card__icon">{icon("message")}</div>
          <h3>Clear communication</h3>
          <p>Written updates, documentation and presentations that keep status, decisions and next steps easy to follow.</p>
          <a class="card__link" href="skills.html">See my skills {arrow()}</a>
        </article>'''

    tool_cards = ""
    for name, key, note in [
        ("Microsoft Excel", "grid", "Formulas, formatting, trackers and simple summaries."),
        ("Microsoft Word", "document", "Documents, templates and consistent formatting."),
        ("Microsoft PowerPoint", "monitor", "Slide structure, visuals and clear flow."),
        ("Google Docs", "document", "Collaborative writing and document formatting."),
        ("Canva", "sparkles", "Simple graphics and presentation accents."),
        ("HTML and CSS", "code", "Semantic structure and responsive layout basics."),
    ]:
        tool_cards += f'''
          <div class="tool-card">
            <div class="tool-card__icon">{tool_icon(key)}</div>
            <div class="tool-card__body">
              <strong>{name}</strong>
              <small>{note}</small>
              <span class="pill">Intermediate</span>
            </div>
          </div>'''

    featured = [p for p in PROJECTS if p["slug"] in ("budget-tracker", "responsive-landing", "file-organisation", "meeting-notes")]

    return page(
        "Ronel Flamengco — Technology-Driven Executive Virtual Assistant",
        "Ronel Flamengco is an ICT teacher and Computer Science graduate preparing to offer part-time, remote Executive Virtual Assistant support. See services, skills, tools and labelled practice projects.",
        "home",
        f'''
<section class="hero">
  <div class="container hero__grid">
    <div>
      <p class="eyebrow">Executive Virtual Assistant · Remote</p>
      <h1>Technology-Driven<br>Support.<br><em>Organised Workflows.</em><br>Reliable Execution.</h1>
      <p class="lead">I help busy professionals manage administrative tasks, organise digital information, prepare documents, and maintain productive workflows through reliable administrative and technical support.</p>
      <div class="hero__actions">
        <a class="btn btn--charcoal" href="contact.html#contact-form">Discuss your workload {arrow()}</a>
        <a class="btn btn--ghost" href="{RESUME}" download>{icon("download")} Résumé (PDF)</a>
      </div>
      <ul class="hero__meta">
        <li>Part-time engagements</li>
        <li>Remote</li>
        <li>US time zones</li>
        <li>ICT teaching since 2019</li>
      </ul>
    </div>
    <div class="hero__visual">
      <div class="portrait-frame">
        <img src="assets/img/profile.jpg?v=2" alt="Portrait of Ronel Flamengco, ICT teacher and Executive Virtual Assistant" width="600" height="720">
                <div class="portrait-frame__caption"><span>Ronel Flamengco</span><span>Executive Virtual Assistant</span></div>
      </div>
      <div class="float-card float-card--a">
        <div class="float-card__icon">{icon("clock")}</div>
        <div><strong>8 years</strong><span>ICT teaching, 2019–Present</span></div>
      </div>
      <div class="float-card float-card--b">
        <div class="float-card__icon">{icon("graduation")}</div>
        <div><strong>BSCS</strong><span>Computer Science · Internet Programming</span></div>
      </div>
    </div>
  </div>
</section>

<section class="stats" aria-label="Key facts">
  <div class="container stats__grid">
    <div class="stats__item"><span class="stats__num">8</span><span>Years of ICT teaching experience, 2019–Present</span></div>
    <div class="stats__item"><span class="stats__num">BSCS</span><span>Bachelor of Science in Computer Science, Internet Programming</span></div>
    <div class="stats__item"><span class="stats__num">12</span><span>Service areas I am prepared to offer</span></div>
    <div class="stats__item"><span class="stats__num">3</span><span>Skill groups: administrative, technical, communication</span></div>
  </div>
</section>

<section class="section section--white">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">What I do</p>
        <h2>Administrative support with a technical edge.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">Part-time support for the work that fills a calendar and an inbox: the documents, information, schedules and follow-ups that keep a professional moving.</p>
        <a class="btn btn--ghost btn--sm" href="services.html">Explore all 12 services {arrow()}</a>
      </div>
    </div>
    <div class="grid-3">{focus_cards}</div>
  </div>
</section>

<section class="section">
  <div class="container split">
    <div class="split__copy reveal">
      <p class="eyebrow">Why this works</p>
      <h2>Teaching taught me to explain systems. I apply that to your workflow.</h2>
      <p>I have spent eight years as an ICT teacher, which means a lot of my work has been about more than delivering content: breaking ideas into steps, checking understanding, and making sure the next person can pick the work up.</p>
      <p>My Computer Science degree, major in Internet Programming, adds a technical foundation — enough to work confidently with spreadsheets, web basics and digital tools without needing to be a specialist in every one.</p>
      <p>I am preparing to offer part-time executive virtual assistant support to busy professionals. This site is an honest overview of that practice: my teaching experience, my degree and labelled practice projects.</p>
      <div class="split__actions">
        <a class="btn btn--charcoal" href="about.html">Read my story</a>
        <a class="btn btn--ghost" href="services.html">See how I can help</a>
      </div>
    </div>
    <div class="split__visual split__visual--sand reveal">
      <svg viewBox="0 0 560 620" width="560" height="620" role="img" aria-label="A four-step workflow diagram: brief, structure, deliver and review.">
        <rect x="12" y="12" width="536" height="596" rx="30" fill="#faf8f3" opacity="0.45"/>
        <rect x="30" y="80" width="200" height="100" rx="18" fill="#faf8f3" stroke="#d8d0c2"/>
        <rect x="50" y="108" width="120" height="10" rx="5" fill="#d8d0c2"/>
        <rect x="50" y="126" width="150" height="8" rx="4" fill="#e8e3d9"/>
        <rect x="50" y="144" width="110" height="8" rx="4" fill="#e8e3d9"/>
        <text x="50" y="170" font-family="Manrope, Arial" font-size="14" font-weight="700" fill="#2b2a27">Brief</text>

        <rect x="330" y="80" width="200" height="100" rx="18" fill="#faf8f3" stroke="#d8d0c2"/>
        <rect x="350" y="108" width="140" height="10" rx="5" fill="#d8d0c2"/>
        <rect x="350" y="126" width="160" height="8" rx="4" fill="#e8e3d9"/>
        <rect x="350" y="144" width="130" height="8" rx="4" fill="#e8e3d9"/>
        <text x="350" y="170" font-family="Manrope, Arial" font-size="14" font-weight="700" fill="#2b2a27">Structure</text>

        <rect x="330" y="410" width="200" height="100" rx="18" fill="#faf8f3" stroke="#d8d0c2"/>
        <rect x="350" y="438" width="150" height="10" rx="5" fill="#d8d0c2"/>
        <rect x="350" y="456" width="160" height="8" rx="4" fill="#e8e3d9"/>
        <rect x="350" y="474" width="120" height="8" rx="4" fill="#e8e3d9"/>
        <text x="350" y="500" font-family="Manrope, Arial" font-size="14" font-weight="700" fill="#2b2a27">Deliver</text>

        <rect x="30" y="410" width="200" height="100" rx="18" fill="#faf8f3" stroke="#d8d0c2"/>
        <rect x="50" y="438" width="140" height="10" rx="5" fill="#d8d0c2"/>
        <rect x="50" y="456" width="160" height="8" rx="4" fill="#e8e3d9"/>
        <rect x="50" y="474" width="110" height="8" rx="4" fill="#e8e3d9"/>
        <text x="50" y="500" font-family="Manrope, Arial" font-size="14" font-weight="700" fill="#2b2a27">Follow through</text>

        <line x1="232" y1="130" x2="318" y2="130" stroke="#8a7a5e" stroke-width="2"/>
        <polyline points="311 123 323 130 311 137" fill="none" stroke="#8a7a5e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        <line x1="430" y1="182" x2="430" y2="398" stroke="#8a7a5e" stroke-width="2"/>
        <polyline points="423 391 430 403 437 391" fill="none" stroke="#8a7a5e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        <line x1="328" y1="460" x2="242" y2="460" stroke="#8a7a5e" stroke-width="2"/>
        <polyline points="249 453 237 460 249 467" fill="none" stroke="#8a7a5e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        <line x1="130" y1="408" x2="130" y2="192" stroke="#8a7a5e" stroke-width="2"/>
        <polyline points="123 199 130 187 137 199" fill="none" stroke="#8a7a5e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>

        <circle cx="280" cy="295" r="45" fill="#2b2a27"/>
        <text x="280" y="286" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="30" fill="#cdbfa6">8</text>
        <text x="280" y="304" text-anchor="middle" font-family="Manrope, Arial" font-size="8" font-weight="700" fill="#faf8f3" letter-spacing="1.2">YEARS</text>
      </svg>
    </div>
  </div>
</section>

<section class="section section--deep">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">Tools and software</p>
        <h2>Current tools, stated at the right level.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">A clear baseline matters more than a long list. Here are six of the tools I use for everyday work, with proficiency shown honestly on the Tools page.</p>
        <a class="btn btn--light btn--sm" href="tools.html">See all 14 tools {arrow()}</a>
      </div>
    </div>
    <div class="tools-grid">{tool_cards}</div>
    <p class="plain-note">Ten tools at an intermediate level and four at a basic level. Levels reflect my current working ability, not a claim of professional certifications.</p>
  </div>
</section>

<section class="section section--white">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">Practice projects</p>
        <h2>Made to show how I think, organise and build.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">A small selection of practice exercises. Each one is labelled, with its purpose, tools and skills shown clearly.</p>
        <a class="btn btn--ghost btn--sm" href="portfolio.html">Browse all 10 projects {arrow()}</a>
      </div>
    </div>
    {project_grid(featured)}
    <a class="more-card" href="portfolio.html">
      <div>
        <span class="pill pill--light">10 practice projects</span>
        <h3>See the full practice gallery</h3>
        <p>Filter by category, open every project and see its purpose, tools, skills and a note about what it is.</p>
      </div>
      <span class="more-arrow" aria-hidden="true">→</span>
    </a>
    {portfolio_dialog(featured)}
    <p class="plain-note">All projects are practice or learning exercises — not client engagements. Add your own screenshots and project links as your practice develops.</p>
  </div>
</section>

{cta_band(
    "Start with one task, not a transformation.",
    "Tell me what is filling your week. I will respond with how I can help, what I would need and whether we are a good fit for a part-time arrangement.",
    "contact.html#contact-form",
    "Discuss your workload",
    "services.html",
    "Review the services",
)}
''',
    )


# ------------------------------------------------------------------ about
def about():
    return page(
        "About Me — Ronel Flamengco, ICT Teacher and Computer Science Graduate",
        "Meet Ronel Flamengco: an ICT teacher since 2019 with a BSCS in Internet Programming, preparing to offer part-time, remote Executive Virtual Assistant support.",
        "about",
        f'''
{page_hero(
    "About Me",
    "An ICT teacher with a Computer Science foundation — and a workflow mindset.",
    "I am Ronel Flamengco, an ICT teacher since 2019 with a Bachelor of Science in Computer Science, major in Internet Programming. I am now preparing to offer part-time executive virtual assistant support to busy professionals, combining administrative discipline with technical confidence.",
    ["8 years teaching", "2019–Present", "Remote", "US time zones"],
)}

<section class="section">
  <div class="container split">
    <div class="split__copy reveal">
      <p class="eyebrow">My story</p>
      <h2>Clarity is a skill I learned in the classroom.</h2>
      <p>For eight years I have planned and delivered technology lessons, created digital learning materials, and used spreadsheets and documentation to keep complex information organised. That work has been part teaching, part systems design: understanding the learner, breaking a topic into steps, and building something that works after the lesson ends.</p>
      <p>My degree in Computer Science, major in Internet Programming, gave me a foundation in programming, logic and structured problem-solving. It also gave me enough technical confidence to work with spreadsheets, forms, websites and the tools professionals already use — without pretending to be a specialist in every one.</p>
      <p>I am now focusing on part-time executive virtual assistant support. I am transparent about where I am: this site presents my teaching experience, degree and labelled practice projects. It does not claim previous professional VA employment or client results.</p>
      <p>English is my working language at an intermediate level, and I am happy to discuss communication needs and how to keep written updates clear and useful.</p>
      <div class="split__actions">
        <a class="btn btn--charcoal" href="services.html">See how I can help</a>
        <a class="btn btn--ghost" href="contact.html#contact-form">Start a conversation</a>
      </div>
    </div>
    <div class="split__visual split__visual--sand reveal">
      <svg viewBox="0 0 520 600" width="520" height="600" role="img" aria-label="An illustration of documents, a spreadsheet and technology tools.">
        <circle cx="260" cy="290" r="210" fill="#faf8f3" opacity="0.55"/>
        <rect x="150" y="96" width="270" height="360" rx="22" fill="#faf8f3" stroke="#d8d0c2" transform="rotate(5 285 276)"/>
        <rect x="170" y="124" width="230" height="64" rx="12" fill="#2b2a27" transform="rotate(5 285 156)"/>
        <text x="198" y="166" font-family="Manrope, Arial" font-size="16" font-weight="700" fill="#faf8f3" transform="rotate(5 285 156)">Working notes</text>
        <rect x="198" y="214" width="190" height="9" rx="4" fill="#e8e3d9" transform="rotate(5 285 218)"/>
        <rect x="198" y="236" width="220" height="8" rx="4" fill="#e8e3d9" transform="rotate(5 285 240)"/>
        <rect x="198" y="258" width="160" height="8" rx="4" fill="#e8e3d9" transform="rotate(5 285 262)"/>
        <rect x="198" y="296" width="86" height="44" rx="8" fill="#8a7a5e" opacity="0.9" transform="rotate(5 241 318)"/>
        <rect x="298" y="302" width="70" height="36" rx="8" fill="#cdbfa6" opacity="0.65" transform="rotate(5 333 320)"/>

        <g transform="translate(330 300) rotate(-7)">
          <rect x="0" y="0" width="230" height="290" rx="18" fill="#faf8f3" stroke="#d8d0c2"/>
          <rect x="0" y="0" width="230" height="54" rx="18" fill="#2b2a27"/>
          <rect x="0" y="40" width="230" height="14" fill="#2b2a27"/>
          <text x="22" y="36" font-family="Manrope, Arial" font-size="13" font-weight="700" fill="#cdbfa6">SPREADSHEET</text>
          <rect x="22" y="82" width="70" height="10" rx="4" fill="#e8e3d9"/>
          <rect x="106" y="82" width="80" height="10" rx="4" fill="#e8e3d9"/>
          <rect x="22" y="108" width="186" height="8" rx="4" fill="#e8e3d9"/>
          <rect x="22" y="128" width="160" height="8" rx="4" fill="#e8e3d9"/>
          <rect x="22" y="174" width="186" height="46" rx="8" fill="#f1ece2"/>
          <rect x="40" y="190" width="50" height="14" rx="4" fill="#8a7a5e"/>
          <rect x="40" y="214" width="120" height="8" rx="4" fill="#e8e3d9"/>
        </g>

        <g transform="translate(80 390) rotate(-4)">
          <rect x="0" y="0" width="190" height="120" rx="14" fill="#faf8f3" stroke="#d8d0c2"/>
          <rect x="18" y="22" width="120" height="12" rx="5" fill="#2b2a27"/>
          <rect x="18" y="48" width="154" height="8" rx="4" fill="#e8e3d9"/>
          <rect x="18" y="68" width="130" height="8" rx="4" fill="#e8e3d9"/>
          <rect x="18" y="94" width="70" height="24" rx="12" fill="#8a7a5e"/>
        </g>

        <circle cx="440" cy="150" r="46" fill="#8a7a5e" opacity="0.16"/>
        <circle cx="440" cy="150" r="22" fill="none" stroke="#8a7a5e" stroke-width="2"/>
      </svg>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">What I bring</p>
        <h2>A teaching background and a technical foundation.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">Six things I draw on when I support a busy professional — from classroom practice to the tools of the work.</p>
      </div>
    </div>
    <div class="grid-3">
      <article class="card">
        <div class="card__icon">{icon("monitor")}</div>
        <h3>ICT education</h3>
        <p>Eight years of planning, delivering and adjusting technology lessons for different learners and levels.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("code")}</div>
        <h3>Computer Science</h3>
        <p>A BSCS with a major in Internet Programming, with grounding in programming, logic and structured problem-solving.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("layers")}</div>
        <h3>Digital productivity</h3>
        <p>Comfortable with office and Google tools for documents, spreadsheets, email and online meetings.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("document")}</div>
        <h3>Documentation</h3>
        <p>Creating clear materials, templates and written explanations that can be reused rather than rewritten.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("code")}</div>
        <h3>Technical skills</h3>
        <p>HTML, CSS, C programming, basic website development, spreadsheet system development and desktop publishing.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("check")}</div>
        <h3>Administrative support</h3>
        <p>A working knowledge of the tasks that keep a professional organised: files, schedules, records and follow-ups.</p>
      </article>
    </div>
  </div>
</section>

<section class="section section--white">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">The connection</p>
        <h2>How teaching translates into executive support.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">The core of good assistance is not a different job. It is the same discipline: understand the task, structure it, do it well and leave it easy to pick up.</p>
      </div>
    </div>
    <div class="grid-4">
      <article class="card">
        <div class="card__icon">{icon("bulb")}</div>
        <h3>Technical instruction</h3>
        <p>Explaining a process step by step, checking that it landed, and adjusting when it did not.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("document")}</div>
        <h3>Digital documentation</h3>
        <p>Building templates and materials that stay useful after the first lesson, not just during it.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("grid")}</div>
        <h3>Spreadsheet development</h3>
        <p>Structuring data and formulas so records are consistent, reviewable and easy to update.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("pen")}</div>
        <h3>Content creation</h3>
        <p>Writing and designing slides and documents with a clear reader and a clear purpose in mind.</p>
      </article>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">At a glance</p>
        <h2>The facts, without the padding.</h2>
      </div>
    </div>
    <div class="facts">
      <div class="fact"><span class="fact__icon">{icon("briefcase")}</span><div><strong>ICT Teacher, 2019–Present</strong><span>Current employment background</span></div></div>
      <div class="fact"><span class="fact__icon">{icon("clock")}</span><div><strong>8 years of teaching experience</strong><span>Across technology and digital skills</span></div></div>
      <div class="fact"><span class="fact__icon">{icon("graduation")}</span><div><strong>BSc Computer Science</strong><span>Major in Internet Programming</span></div></div>
      <div class="fact"><span class="fact__icon">{icon("target")}</span><div><strong>Part-time VA support</strong><span>Prepared to offer, not a record of past engagements</span></div></div>
      <div class="fact"><span class="fact__icon">{icon("globe")}</span><div><strong>Remote</strong><span>Work preference, with mutually agreed hours</span></div></div>
      <div class="fact"><span class="fact__icon">{icon("clock")}</span><div><strong>US time zones</strong><span>Mutually agreed working hours</span></div></div>
      <div class="fact"><span class="fact__icon">{icon("message")}</span><div><strong>English: Intermediate</strong><span>Happy to discuss communication needs</span></div></div>
      <div class="fact"><span class="fact__icon">{icon("badge")}</span><div><strong>Certifications: none currently provided</strong><span>No credentials listed that I do not hold</span></div></div>
    </div>
  </div>
</section>

<section class="section section--white">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">Credentials</p>
        <h2>Education and certifications, kept accurate.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">My degree is the clearest credential I have. I will add certifications only when I have them.</p>
      </div>
    </div>
    <div class="grid-2">
      <article class="card">
        <div class="card__icon">{icon("graduation")}</div>
        <h3>Bachelor of Science in Computer Science</h3>
        <p>Major in Internet Programming. Universidad De Dagupan, 2008.</p>
        <a class="card__link" href="education.html">View education {arrow()}</a>
      </article>
      <article class="card">
        <div class="card__icon">{icon("badge")}</div>
        <h3>Certifications</h3>
        <p>None currently provided. I do not list credentials I do not hold.</p>
        <a class="card__link" href="education.html#certifications">View credentials {arrow()}</a>
      </article>
    </div>
  </div>
</section>

<section class="section section--charcoal">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">How I work</p>
        <h2>Reliable, clear and careful with what you trust me with.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">These are the standards I would bring to a part-time engagement — and the things I would want to agree with you from the start.</p>
      </div>
    </div>
    <div class="grid-2">
      <div class="principle"><span class="principle__num">01</span><h3>Reliability</h3><p>You know what I took on, what it depends on and when it is due. I flag problems early, not at the deadline.</p></div>
      <div class="principle"><span class="principle__num">02</span><h3>Clarity</h3><p>I confirm the brief, name my assumptions and write updates in plain language.</p></div>
      <div class="principle"><span class="principle__num">03</span><h3>Follow-through</h3><p>I close loops: files are named, notes are attached and next steps are recorded.</p></div>
      <div class="principle"><span class="principle__num">04</span><h3>Discretion</h3><p>Client information is treated as confidential and handled only as needed for the work.</p></div>
    </div>
  </div>
</section>

{cta_band(
    "Have a workload that needs a calm, organised hand?",
    "Share a few details about the work and the timeframe. I will reply with how I can help and what I would need to start.",
    "contact.html#contact-form",
    "Start a conversation",
    "services.html",
    "See the services",
)}
''',
    )


# ------------------------------------------------------------------ skills
def skills():
    groups = ""
    for group in SKILL_GROUPS:
        items = "".join(f"<li>{item}</li>" for item in group["skills"])
        groups += f'''
      <section class="skill-group">
        <div class="skill-group__head">
          <div class="skill-group__index">{group["index"]}</div>
          <div>
            <h2>{group["title"]}</h2>
            <p>{group["description"]}</p>
          </div>
          <div class="skill-group__count">{len(group["skills"])} skills</div>
        </div>
        <ul class="skill-list">{items}</ul>
      </section>'''

    steps = ""
    for i, (title, text) in enumerate(WORK_STEPS, start=1):
        steps += f'''
      <article class="card">
        <div class="card__icon">{icon("tasks" if i == 1 else "clipboard" if i == 2 else "document" if i == 3 else "refresh")}</div>
        <h3>{title}</h3>
        <p>{text}</p>
      </article>'''

    return page(
        "Skills and Expertise — Ronel Flamengco",
        "Administrative, technical and communication skills for part-time executive virtual assistant support, grouped by the work they support.",
        "skills",
        f'''
{page_hero(
    "Skills and Expertise",
    "Skills organised around the work — not just the keyword list.",
    "Administrative execution, technical fundamentals and communication. The groups below reflect what I can bring to a part-time executive support role; tool levels are stated separately.",
    ["Administrative", "Technical", "Communication and organisation"],
)}

<section class="section section--white">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">Capability areas</p>
        <h2>Three areas, one working style.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">I list skills by capability, not by years of virtual assistant work. The tools and their levels are on the next page.</p>
      </div>
    </div>
    {groups}
  </div>
</section>

<section class="section section--sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">How I apply them</p>
        <h2>A repeatable way of working.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">Skills matter most when they turn into a clear handoff. These are the steps I would use for most tasks.</p>
      </div>
    </div>
    <div class="grid-4">{steps}</div>
  </div>
</section>

<section class="section">
  <div class="container split">
    <div class="reveal">
      <div class="pull">
        <p>“I'd rather show a clear, accurate baseline than overstate experience.”</p>
        <cite>Ronel Flamengco</cite>
      </div>
    </div>
    <div class="split__copy reveal">
      <p class="eyebrow">Skill notes and boundaries</p>
      <h2>Clear about what I can do — and what I would check.</h2>
      <p>A good support relationship depends on honesty as much as capability. These notes explain how I would handle the edges of the work.</p>
      <ul class="numbered-list">
        <li><strong>Skills by capability</strong>The lists describe what I can do, not a claim of previous professional VA employment.</li>
        <li><strong>Tools have separate levels</strong>Intermediate and basic are stated separately on the Tools page.</li>
        <li><strong>No invented credentials</strong>I do not list certifications, clients, testimonials or results I cannot verify.</li>
        <li><strong>Outside my current level</strong>If a task needs a skill I do not have yet, I would say so and agree a plan rather than guess.</li>
      </ul>
      <div class="split__actions">
        <a class="btn btn--charcoal" href="contact.html#contact-form">Discuss a task</a>
        <a class="btn btn--ghost" href="tools.html">See tool levels</a>
      </div>
    </div>
  </div>
</section>

{cta_band(
    "Have a task that is not on this list?",
    "Send the details and I will tell you honestly whether it is a good fit, what I would need and how I would approach it.",
    "contact.html#contact-form",
    "Ask about your task",
    "tools.html",
    "Review tools",
)}
''',
    )


# ------------------------------------------------------------------ tools
def tools():
    def tool_card(name, key, note, level):
        pill_class = "pill pill--basic" if level == "Basic" else "pill"
        return f'''
            <div class="tool-card">
              <div class="tool-card__icon">{tool_icon(key)}</div>
              <div class="tool-card__body">
                <strong>{name}</strong>
                <small>{note}</small>
                <span class="{pill_class}">{level}</span>
              </div>
            </div>'''

    def tier(group):
        grid_class = "tools-grid tools-grid--two" if group["tier"] == "Basic" else "tools-grid"
        subs = ""
        for label, icon_name, items in group["categories"]:
            cards = "".join(tool_card(name, key, note, group["tier"]) for name, key, note in items)
            subs += f'''
          <div class="tool-sub">
            <h3><span class="pill pill--muted">{icon(icon_name)} {label}</span></h3>
            <div class="{grid_class}">{cards}</div>
          </div>'''
        return f'''
    <section class="tool-group">
      <div class="tool-group__head">
        <div>
          <p class="eyebrow">{group["tier"]}</p>
          <h2>{"Ten tools I can use for everyday professional work." if group["tier"] == "Intermediate" else "Four tools I know at a basic level."}</h2>
        </div>
        <span class="pill">{sum(len(c[2]) for c in group["categories"])} tools</span>
      </div>
      <p class="lead" style="max-width:68ch; margin-bottom:34px">{group["note"]}</p>
      {subs}
    </section>'''

    return page(
        "Tools and Software — Ronel Flamengco",
        "Microsoft Office, Google, Canva, Zoom, HTML/CSS and C programming with intermediate and basic proficiency levels stated honestly.",
        "tools",
        f'''
{page_hero(
    "Tools and Software",
    "Tools and software, with proficiency levels stated honestly.",
    "These levels reflect my current working level. I would rather show a clear, accurate baseline than overstate experience — and I am happy to discuss a short trial task if you want to test the fit.",
    ["Intermediate", "Basic", "No certifications claimed"],
)}

<section class="section section--white">
  <div class="container">
    {tier(TOOL_GROUPS[0])}
    {tier(TOOL_GROUPS[1])}
  </div>
</section>

<section class="section section--sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">How to read the levels</p>
        <h2>Plain definitions, no inflated labels.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">If you are comparing profiles, these are the working definitions I am using.</p>
      </div>
    </div>
    <div class="grid-3">
      <article class="card">
        <div class="card__icon">{icon("check")}</div>
        <h3>Intermediate</h3>
        <p>Comfortable using the tool for everyday professional work, including formatting, organising and basic troubleshooting with guidance.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("layers")}</div>
        <h3>Basic</h3>
        <p>Familiar with the tool and able to complete common tasks with some guidance or reference.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("search")}</div>
        <h3>Need a specific tool?</h3>
        <p>Tell me what you use. I will say whether it is within my current level and what a sensible next step would be.</p>
      </article>
    </div>
    <div class="split__actions">
      <a class="btn btn--charcoal" href="contact.html#contact-form">Discuss your stack</a>
      <a class="btn btn--ghost" href="services.html">See the services</a>
    </div>
  </div>
</section>

{cta_band(
    "Want to test the fit with a real task?",
    "Send a small, well-defined piece of work and I will respond with how I would approach it and what I need from you.",
    "contact.html#contact-form",
    "Start with a task",
    "skills.html",
    "Review my skills",
)}
''',
    )


# ------------------------------------------------------------------ services
def services():
    cards = ""
    for i, s in enumerate(SERVICES, start=1):
        tags = "".join(f'<span class="tag">{t}</span>' for t in s["tags"])
        cards += f'''
      <article class="service">
        <div class="service__top">
          <div class="service__icon">{icon(s["icon"])}</div>
          <span class="service__num">{i:02d}</span>
        </div>
        <h3>{s["title"]}</h3>
        <p>{s["text"]}</p>
        <div class="service__tags">{tags}</div>
      </article>'''

    steps = ""
    for i, (title, text) in enumerate(WORK_STEPS, start=1):
        steps += f'''
      <article class="card">
        <span class="stats__num" style="color:#8a7a5e; font-size:1.6rem; display:block; margin-bottom:12px">0{i}</span>
        <h3>{title}</h3>
        <p>{text}</p>
      </article>'''

    return page(
        "Services — Part-Time Executive Virtual Assistant Support",
        "Administrative, email, calendar, meeting, document, spreadsheet, research, reporting, presentation, travel and file-organisation services prepared for part-time remote work.",
        "services",
        f'''
{page_hero(
    "Services",
    "Twelve services I am prepared to offer — part-time, remote and built around your workflow.",
    "These are the areas I can support. I will scope each one before starting so you know what is included, what I need and how we will review the work.",
    ["Part-time", "Remote", "US time zones", "Practice, not past engagements"],
)}

<section class="section section--white">
  <div class="container">
    <div class="pull" style="max-width: 100%; margin-bottom: 44px">
      <p>These are services I am prepared to deliver, not a record of previous paid VA engagements. I will be clear about scope, my current level and anything I need to check before starting.</p>
      <cite>How to read this page</cite>
    </div>
    <div class="service-grid">{cards}</div>
  </div>
</section>

<section class="section section--sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">How an engagement works</p>
        <h2>A clear process from first message to handover.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">Most of the work goes well when the boundaries are clear. Here is the rhythm I would suggest.</p>
      </div>
    </div>
    <div class="grid-4">{steps}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">Before you start</p>
        <h2>What helps me do the work well.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">You do not need a perfect brief. A few clear details are enough to begin.</p>
      </div>
    </div>
    <div class="grid-2">
      <article class="card">
        <div class="card__icon">{icon("clipboard")}</div>
        <h3>What I need from you</h3>
        <ul>
          <li>A short brief: what the task is, why it matters and when it is needed.</li>
          <li>Access only to the accounts and files required — tell me what to avoid.</li>
          <li>One example of your usual format, if possible.</li>
          <li>Your preferred channel and working hours, including time zone.</li>
          <li>A named person for questions and a time to review the output.</li>
        </ul>
      </article>
      <article class="card">
        <div class="card__icon">{icon("shield-check")}</div>
        <h3>How I will confirm the work</h3>
        <ul>
          <li>Scope, deliverables and how revisions work — in writing before starting.</li>
          <li>What I will do independently and where I will check with you.</li>
          <li>Communication hours and how quickly you can expect a reply.</li>
          <li>A clear handover: files, notes and next steps.</li>
          <li>An honest answer if the task is outside my current level.</li>
        </ul>
      </article>
    </div>
  </div>
</section>

{cta_band(
    "Tell me what is on your list.",
    "A short description is enough. I will reply with whether it is a good fit, what I would need and how I would approach it.",
    "contact.html#contact-form",
    "Discuss your workload",
    "portfolio.html",
    "See practice projects",
)}
''',
    )


# ------------------------------------------------------------------ portfolio
def portfolio():
    return page(
        "Portfolio and Work Samples — Practice Projects",
        "Labelled practice projects in spreadsheets, HTML/CSS, Microsoft Office, presentations and administrative workflows. No client engagements are represented.",
        "portfolio",
        f'''
{page_hero(
    "Portfolio",
    "Practice projects that show how I think, organise and build.",
    "Every project on this page is a practice or learning exercise unless labelled otherwise. I am adding my own work as I go; none of these are client engagements.",
    ["10 practice projects", "5 categories", "Labelled and editable"],
)}

<section class="section section--white">
  <div class="container">
    {filter_bar(PROJECTS)}
    {project_grid(PROJECTS)}
    <p class="plain-note">Filters are for browsing. Every card includes its purpose, tools, skills and a note about the project; open one for the full detail.</p>
  </div>
  {portfolio_dialog(PROJECTS)}
</section>

<section class="section section--sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">Add your own work</p>
        <h2>A simple way to build a real portfolio.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">The gallery is designed to accept screenshots, documents and project links. Replace the sample entries with your own practice or professional work.</p>
      </div>
    </div>
    <div class="grid-3">
      <article class="card">
        <div class="card__icon">{icon("image")}</div>
        <h3>1. Capture the work</h3>
        <p>Take a screenshot or export a PDF, or save the link to a live project. Use a clear, uncluttered preview.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("clipboard")}</div>
        <h3>2. Add the details</h3>
        <p>Title, purpose, description, tools used, skills demonstrated, preview and a label: practice, learning or client.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("sparkles")}</div>
        <h3>3. Publish and review</h3>
        <p>Add the image to <code>assets/img/portfolio/</code> and the project entry in the site data, then check the card and detail view before sharing.</p>
      </article>
    </div>
    <div class="editable-note" style="margin-top: 28px">
      {icon("pen")}
      <div><strong>Current entries are sample practice projects.</strong> Replace or remove them before publication. Do not add client work, personal data or screenshots that contain confidential information. Every project should state clearly whether it is practice, learning or client work.</div>
    </div>
  </div>
</section>

{cta_band(
    "Have a project you would like to feature?",
    "Send a preview, a short description and what the project was meant to demonstrate. I will help present it clearly and honestly.",
    "contact.html#contact-form",
    "Send a project",
    "services.html",
    "Review the services",
)}
''',
    )


# ------------------------------------------------------------------ experience
def experience():
    return page(
        "Professional Experience — ICT Teacher, 2019–Present",
        "Eight years of ICT teaching experience, digital material creation, spreadsheet development, documentation and task organisation.",
        "experience",
        f'''
{page_hero(
    "Professional Experience",
    "Eight years of teaching technology, materials and processes.",
    "My current role is ICT Teacher, 2019–Present. It combines curriculum delivery, digital material creation, spreadsheet work, documentation and task organisation — the same underlying skills that support executive assistance.",
    ["ICT Teacher", "2019–Present", "8 years", "St. Michael School By-the-Sea, Inc."],
)}

<section class="section section--white">
  <div class="container">
    <div class="experience-hero-card">
      <div class="experience-role">
        <span class="experience-dot" aria-hidden="true"></span>
        <div>
          <h2>ICT Teacher</h2>
          <p class="role-meta"><strong>2019–Present</strong> · 8 years · <strong>St. Michael School By-the-Sea, Inc.</strong></p>
        </div>
      </div>
      <div class="experience-aside">
        <span class="year">2019—Present</span>
        <span>Ongoing role</span>
      </div>
    </div>

    <div class="editable-note" style="margin-top: 24px">
      {icon("pen")}
      <div><strong>Editable fields:</strong> exact dates and 2–3 specific achievements. Replace the placeholders before publication. This site intentionally does not invent employment history or achievements.</div>
    </div>

    <div class="grid-2" style="margin-top: 32px; align-items: start">
      <div class="timeline">
        <div class="timeline__item">
          <div class="timeline__card">
            <h3>Role details and responsibilities</h3>
            <span class="timeline-meta">2019–Present · St. Michael School By-the-Sea, Inc.</span>
            <p>Relevant responsibilities and focus areas:</p>
            <ul>
              <li>Planned and delivered ICT lessons and learning activities.</li>
              <li>Created and maintained digital learning materials and classroom resources.</li>
              <li>Used spreadsheets to organise records, track progress and prepare reports.</li>
              <li>Documented processes, resources and instructions for reuse.</li>
              <li>Supported students with technology use, troubleshooting and digital tasks.</li>
              <li>Organised classroom and administrative information to keep lessons running smoothly.</li>
            </ul>
            <p class="plain-note" style="margin-top: 20px">Add your own specific examples and achievements here. A short, concrete example is more useful than a longer list of general duties.</p>
          </div>
        </div>
      </div>

      <article class="card">
        <div class="card__icon">{icon("target")}</div>
        <h3>Role at a glance</h3>
        <p>A teaching role built around explaining technology, creating useful materials and keeping information organised.</p>
        <ul style="margin-top: 16px">
          <li><strong>Focus:</strong> ICT education and digital learning support</li>
          <li><strong>Duration:</strong> 2019–Present (8 years)</li>
          <li><strong>Key activities:</strong> curriculum delivery, digital materials, spreadsheets, documentation, student support, organisation</li>
          <li><strong>Transferable value:</strong> clear instruction, structured records, reliable follow-through</li>
        </ul>
        <a class="card__link" href="education.html">See education {arrow()}</a>
      </article>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">What this role has built</p>
        <h2>Teaching skills that map directly to support work.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">The role was not a rehearsal for admin work. It was practice in the things that make support work possible: clarity, structure and follow-through.</p>
      </div>
    </div>
    <div class="grid-4">
      <article class="card">
        <div class="card__icon">{icon("bulb")}</div>
        <h3>Clear instruction</h3>
        <p>Explaining processes in a way others can follow, and adjusting when they do not.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("document")}</div>
        <h3>Digital material creation</h3>
        <p>Templates and resources that can be reused, updated and handed over.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("grid")}</div>
        <h3>Spreadsheet development</h3>
        <p>Trackers and records with consistent structure, fields and checks.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("tasks")}</div>
        <h3>Task organisation</h3>
        <p>Managing multiple moving parts without losing the detail or the deadline.</p>
      </article>
    </div>
  </div>
</section>

<section class="section section--white">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">A closer look</p>
        <h2>What the day-to-day practice looked like.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">These are the areas the role involved. Add specifics — tools, class sizes, types of materials or outcomes — once you have them to hand.</p>
      </div>
    </div>
    <div class="grid-2">
      <article class="card">
        <div class="card__icon">{icon("layers")}</div>
        <h3>Day to day</h3>
        <ul>
          <li>Preparing lessons and learning materials for different learners.</li>
          <li>Delivering technology lessons and supporting hands-on use.</li>
          <li>Creating or adapting documents, slides and digital resources.</li>
          <li>Using spreadsheets to organise information and track progress.</li>
          <li>Responding to questions and troubleshooting basic technology issues.</li>
          <li>Keeping records, resources and classroom information up to date.</li>
        </ul>
      </article>
      <article class="card">
        <div class="card__icon">{icon("tools")}</div>
        <h3>Tools and methods</h3>
        <ul>
          <li>ICT curriculum planning and lesson delivery</li>
          <li>Digital documentation and reusable learning materials</li>
          <li>Spreadsheets for records, tracking and simple reports</li>
          <li>Clear written instructions and feedback</li>
          <li>Organisation and prioritisation across concurrent tasks</li>
          <li>A practical, problem-solving approach to technology</li>
        </ul>
        <p class="plain-note" style="margin-top: 18px">Name the specific tools and platforms you used, if you want the site to be more precise.</p>
      </article>
    </div>
  </div>
</section>

<section class="section section--deep">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">Additional experience</p>
        <h2>More can be added — honestly.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">Earlier roles, specific achievements and school details can be added once confirmed. This section is deliberately left open rather than filled with guesses.</p>
      </div>
    </div>
    <div class="editable-note" style="margin-bottom: 24px">
      {icon("pen")}
      <div><strong>To complete:</strong> add exact dates, 2–3 specific achievements, and any earlier roles with dates and responsibilities. Use only information you can verify.</div>
    </div>
    <div class="timeline">
      <div class="timeline__item">
        <div class="timeline__card">
          <h3>Earlier roles and achievements</h3>
          <span class="timeline-meta">Dates and details to be added</span>
          <p>Add a short entry for each relevant role or achievement: what you did, what you created, and what it demonstrated. Keep the same structure as the current role.</p>
        </div>
      </div>
    </div>
  </div>
</section>

{cta_band(
    "Want to talk about the experience behind the role?",
    "Share what you are looking for and I will explain how my teaching background and Computer Science foundation apply to the work.",
    "contact.html#contact-form",
    "Start a conversation",
    "education.html",
    "See my education",
)}
''',
    )


# ------------------------------------------------------------------ education
def education():
    return page(
        "Education and Certifications — Ronel Flamengco",
        "Bachelor of Science in Computer Science, major in Internet Programming, with a clear and honest certification status.",
        "education",
        f'''
{page_hero(
    "Education and Certifications",
    "Education and credentials, kept accurate and easy to update.",
    "My degree is the clearest credential I have. I do not list certifications I do not hold, and I will add them here only when they are earned.",
    ["BSc Computer Science", "Internet Programming", "Universidad De Dagupan · 2008", "No certifications currently"],
)}

<section class="section section--white">
  <div class="container">
    <div class="edu-card">
      <div>
        <div class="edu-card__icon">{icon("graduation")}</div>
        <h2>Bachelor of Science in Computer Science</h2>
        <p>Major in Internet Programming. A Computer Science foundation with a focus on web-based programming and structured problem-solving.</p>
        <span class="edu-detail"><strong>Universidad De Dagupan</strong></span>
        <span class="edu-detail"><strong>2008</strong></span>
      </div>
      <div class="card" style="min-width: 260px">
        <div class="card__icon">{icon("book")}</div>
        <h3>Degree details</h3>
        <ul style="font-size: 0.9rem; color: var(--muted-dark)">
          <li><strong>Qualification:</strong> Bachelor of Science</li>
          <li><strong>Field:</strong> Computer Science</li>
          <li><strong>Major:</strong> Internet Programming</li>
          <li><strong>Institution:</strong> Universidad De Dagupan</li>
          <li><strong>Graduation year:</strong> 2008</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">Why it matters</p>
        <h2>A technical foundation, not just a title.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">The degree is relevant to the work in three practical ways.</p>
      </div>
    </div>
    <div class="grid-3">
      <article class="card">
        <div class="card__icon">{icon("code")}</div>
        <h3>Internet Programming focus</h3>
        <p>A major centred on web-based programming, which connects directly to the HTML, CSS and basic website development work listed in my skills.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("target")}</div>
        <h3>Structured problem-solving</h3>
        <p>Computer Science study builds a habit of breaking a problem into steps, checking assumptions and testing the result.</p>
      </article>
      <article class="card">
        <div class="card__icon">{icon("message")}</div>
        <h3>Digital communication</h3>
        <p>Technical study also requires clear written explanation — the same skill that makes documentation, reports and updates useful.</p>
      </article>
    </div>
  </div>
</section>

<section class="section section--white" id="certifications">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">Certifications</p>
        <h2>No certifications listed yet.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">This is the honest current status. I would rather show an empty, accurate section than fill it with credentials I do not hold.</p>
      </div>
    </div>

    <div class="cert-empty">
      <div class="cert-empty__icon">{icon("badge")}</div>
      <h3>No certifications listed yet</h3>
      <p>I do not currently hold certifications to display. My evidence at this stage is my teaching experience, my Computer Science degree and labelled practice projects. I will add certifications here as I earn them, with the issuer, year and a verification link where available.</p>
      <span class="pill pill--muted">None currently provided</span>
    </div>

    <div class="grid-2" style="margin-top: 32px">
      <article class="card">
        <div class="card__icon">{icon("clipboard")}</div>
        <h3>To add a certification</h3>
        <p>When you earn one, add the details in this format:</p>
        <ul>
          <li>Certification name</li>
          <li>Issuing organisation</li>
          <li>Year earned</li>
          <li>Verification link or credential ID, if available</li>
          <li>What it covers and how it is used</li>
        </ul>
      </article>
      <article class="card">
        <div class="card__icon">{icon("shield-check")}</div>
        <h3>What I am not claiming</h3>
        <p>No professional certifications, vendor credentials or completed training programs are claimed on this site. If a future version of this site lists a certification, it will be a credential I actually hold.</p>
      </article>
    </div>
  </div>
</section>

{cta_band(
    "Want to discuss your requirements before deciding?",
    "Ask about a specific task or tool. I will tell you honestly how I would approach it and whether it is within my current level.",
    "contact.html#contact-form",
    "Start a conversation",
    "services.html",
    "Review the services",
)}
''',
    )


# ------------------------------------------------------------------ contact
def contact():
    services = "".join(f'<option value="{s["title"]}">{s["title"]}</option>' for s in SERVICES)
    return page(
        "Contact — Ronel Flamengco, Executive Virtual Assistant",
        "Contact Ronel Flamengco about part-time, remote Executive Virtual Assistant support. Email, project enquiries and service discussions welcome.",
        "contact",
        f'''
{page_hero(
    "Contact",
    "Let's talk about your workload.",
    "Tell me what you need help with — a recurring admin routine, a document to prepare, or a spreadsheet that needs structure. I will respond with how I can help and what I would need to start.",
    ["Part-time", "Remote", "US time zones", "Email preferred"],
)}

<section class="section section--white">
  <div class="container contact-layout">
    <div class="form-card">
      <h2>Send a message</h2>
      <p>Fields marked <span class="req">*</span> are required. Submitting this form will add your message to a private Google Sheet so I can reply.</p>
      <form id="contact-form" novalidate>
        <div class="form-grid">
          <div class="field">
            <label for="name">Full name <span class="req">*</span></label>
            <input id="name" name="name" type="text" autocomplete="name" required aria-describedby="name-error">
            <span class="field-error" id="name-error" data-error-for="name"></span>
          </div>
          <div class="field">
            <label for="email">Email address <span class="req">*</span></label>
            <input id="email" name="email" type="email" autocomplete="email" required aria-describedby="email-error">
            <span class="field-error" id="email-error" data-error-for="email"></span>
          </div>
          <div class="field">
            <label for="company">Company / organisation <span class="hint">(optional)</span></label>
            <input id="company" name="company" type="text" autocomplete="organization">
          </div>
          <div class="field">
            <label for="timezone">Time zone</label>
            <select id="timezone" name="timezone">
              <option value="">Select your time zone</option>
              <option>US Eastern</option>
              <option>US Central</option>
              <option>US Mountain</option>
              <option>US Pacific</option>
              <option>Other US time zone</option>
              <option>UK / Europe</option>
              <option>Asia-Pacific</option>
              <option>Other</option>
            </select>
          </div>
          <div class="field field--full">
            <label for="service">Service interest</label>
            <select id="service" name="service">
              <option value="">Select a service (or “Not sure yet”)</option>
              {services}
              <option>Not sure yet</option>
            </select>
          </div>
          <div class="field field--full">
            <label for="message">Tell me about the work <span class="req">*</span></label>
            <textarea id="message" name="message" required aria-describedby="message-error" placeholder="What do you need, who is it for, and when is it needed?"></textarea>
            <span class="field-error" id="message-error" data-error-for="message"></span>
          </div>
          <div class="checkbox-field">
            <input id="consent" name="consent" type="checkbox" required aria-describedby="consent-error">
            <label for="consent">I'm happy for Ronel to store these details in a private Google Sheet and reply to this enquiry. <span class="req">*</span></label>
          </div>
          <span class="field-error" id="consent-error" data-error-for="consent" style="grid-column: 1 / -1"></span>
        </div>
        <div class="form-actions">
          <button class="btn btn--charcoal" type="submit">Send message {icon("send")}</button>
          <a class="btn btn--ghost btn--sm" href="mailto:{EMAIL}">Email directly</a>
        </div>
        <div class="form-status" id="form-status" role="status" aria-live="polite"></div>
        <p class="form-note">This form sends your details to a private Google Sheet so I can reply and track your enquiry. If the form fails, email {EMAIL} directly.</p>
      </form>
    </div>

    <aside class="contact-aside">
      <div class="contact-card contact-card--dark">
        <span class="contact-card__label">Email</span>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <p>Part-time · Remote · US time zones with mutually agreed working hours.</p>
        <a class="btn btn--light btn--sm" href="mailto:{EMAIL}">Email me {icon("arrow")}</a>
      </div>

      <div class="contact-card">
        <span class="contact-card__label">At a glance</span>
        <ul class="contact-list">
          <li>{icon("briefcase")}<span><strong>Work preference</strong>Remote, part-time engagements</span></li>
          <li>{icon("clock")}<span><strong>Time zones</strong>US, with mutually agreed working hours</span></li>
          <li>{icon("message")}<span><strong>English</strong>Intermediate; communication needs welcome a discussion</span></li>
          <li>{icon("badge")}<span><strong>Certifications</strong>None currently provided</span></li>
        </ul>
      </div>

      <div class="contact-card">
        <div class="card__icon" style="width:40px;height:40px;margin-bottom:14px">{icon("download")}</div>
        <h3 style="font-size:1.3rem">Résumé</h3>
        <p>A one-page summary of background, focus areas and skills.</p>
        <a class="btn btn--ghost btn--sm btn--block" href="{RESUME}" download>Download résumé (PDF)</a>
      </div>

      <div class="linkedin-placeholder">
        {icon("linkedin")}
        <div><strong>LinkedIn — to be added.</strong> The profile link will appear here once available.</div>
      </div>
    </aside>
  </div>
</section>

<section class="section section--sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">Questions</p>
        <h2>Before you reach out.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">A few practical answers. If yours is not here, ask directly.</p>
      </div>
    </div>
    <div class="faq">
      <details>
        <summary>Are you available part-time?</summary>
        <p class="faq__a">Yes. Part-time support is the intended focus, with a defined scope and a clear schedule. I will confirm availability and working hours after an initial conversation.</p>
      </details>
      <details>
        <summary>Which time zones do you work with?</summary>
        <p class="faq__a">US time zones, with mutually agreed working hours. I will confirm the exact overlap and communication expectations before starting.</p>
      </details>
      <details>
        <summary>What does a first project look like?</summary>
        <p class="faq__a">A short, well-defined task is the best start. I will confirm the scope, what I need, how I will approach it and how we will review the output before any work begins.</p>
      </details>
      <details>
        <summary>Do you work with confidential information?</summary>
        <p class="faq__a">Yes — client information should be treated as confidential and accessed only as needed for the agreed work. Access should follow the least-privilege principle, and you should tell me what to avoid.</p>
      </details>
    </div>
  </div>
</section>

<section class="section section--white">
  <div class="container">
    <div class="section-head">
      <div class="section-head__copy">
        <p class="eyebrow">Working terms</p>
        <h2>The practical details, plainly.</h2>
      </div>
      <div class="section-head__aside">
        <p class="lead">The things clients usually ask about before starting. I would rather agree these explicitly than assume.</p>
      </div>
    </div>
    <div class="grid-3">
      <article class="card term">
        <h3>Availability</h3>
        <p>Part-time and remote. I work a defined weekly block rather than open-ended availability. We agree the hours, days and review schedule before starting.</p>
        <ul>
          <li>Hours and days agreed per engagement</li>
          <li>Review points set before work begins</li>
          <li>Part-time scope, not open-ended availability</li>
        </ul>
      </article>
      <article class="card term">
        <h3>Time zones</h3>
        <p>US time zones, with mutually agreed working hours. I confirm the exact overlap before the first task so meetings and deadlines land when they work for you.</p>
        <ul>
          <li>US time zones</li>
          <li>Working hours agreed together</li>
          <li>Exact overlap confirmed before the first task</li>
        </ul>
      </article>
      <article class="card term">
        <h3>Communication</h3>
        <p>I confirm a response window before starting. I would rather agree a realistic time than promise one and miss it. Updates on longer tasks follow the same agreement.</p>
        <ul>
          <li>Response window agreed before starting</li>
          <li>Updates on longer tasks</li>
          <li>Preferred channel confirmed together</li>
        </ul>
      </article>
      <article class="card term">
        <h3>Confidentiality</h3>
        <p>I am happy to work under an NDA. I use client material only for the agreed work, do not use it in portfolio examples, and limit access to what the task requires. Data-handling terms are agreed before anything is shared.</p>
        <ul>
          <li>NDA available on request</li>
          <li>Least-privilege access</li>
          <li>Data terms agreed before sharing</li>
        </ul>
      </article>
      <article class="card term">
        <h3>What I don't do by default</h3>
        <p>Clear boundaries help the work go well. These can be discussed separately if they are essential to your needs; if you need one, I will tell you honestly whether I am the right fit.</p>
        <ul>
          <li>24/7 emergency coverage</li>
          <li>Legal, tax or accounting advice</li>
          <li>Live customer support (unless separately agreed)</li>
        </ul>
      </article>
      <article class="card term">
        <h3>What makes a good brief</h3>
        <p>You do not need a perfect brief. These details help me scope the work and avoid surprises. A single, well-defined task is the best first step.</p>
        <ul>
          <li>The task, the outcome you want and when it is needed</li>
          <li>Volume or frequency, and the tools/systems involved</li>
          <li>Access level and anything you do not want me to touch</li>
          <li>Your time zone and a named person for questions</li>
        </ul>
      </article>
    </div>
    <p class="plain-note">Specific hours, response times and dates are agreed in writing before work begins.</p>
  </div>
</section>

{cta_band(
    "Start with one task.",
    "A single, well-defined piece of work is the easiest way to see how I operate and whether we are a good fit.",
    "contact.html#contact-form",
    "Send a message",
    "services.html",
    "Review the services",
)}
''',
    )


# ------------------------------------------------------------------ 404
def not_found():
    return page(
        "Page not found — Ronel Flamengco",
        "The page you were looking for could not be found. Return to the portfolio homepage.",
        "",
        f'''
<section class="page-hero">
  <div class="container page-hero__inner">
    <ul class="breadcrumb"><li><a href="index.html">Home</a></li><li>404</li></ul>
    <h1>Page not found.</h1>
    <p class="lead">The link may be old or the page may have moved. You can return to the homepage or get in touch.</p>
    <div class="split__actions" style="margin-top: 28px">
      <a class="btn btn--charcoal" href="index.html">Back to home</a>
      <a class="btn btn--ghost" href="contact.html">Contact me</a>
    </div>
  </div>
</section>''',
    )


# ------------------------------------------------------------------ build
PAGES = {
    "index.html": home(),
    "about.html": about(),
    "skills.html": skills(),
    "tools.html": tools(),
    "services.html": services(),
    "portfolio.html": portfolio(),
    "experience.html": experience(),
    "education.html": education(),
    "contact.html": contact(),
    "404.html": not_found(),
}


def main():
    for filename, html in PAGES.items():
        path = os.path.join(ROOT, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"wrote {filename} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()