"""Generate the static portfolio site from src/projects.json.

Pages: index.html, about.html, projects/<slug>.html, 404.html.
Edit the text in this file or in projects.json, then run:  python3 src/build.py
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = json.loads((ROOT / "src" / "projects.json").read_text(encoding="utf-8"))

NAME = "Nelly Eke Okoroafo"
TITLE = "Epidemiologist & Health Data Scientist"
SITE_URL = "https://nellyro.github.io"
GITHUB = "https://github.com/NellyRo"
EMAIL = "nellyrolandeke@gmail.com"
LINKEDIN = ""          # add the full profile URL to show a LinkedIn button
CV_FILE = ""           # e.g. "assets/Nelly-Eke-Okoroafo-CV.pdf" once the CV is ready
PHOTO = "assets/img/nelly-eke-okoroafo.jpg"

LEAD = ("I turn complex clinical, EHR and population health data into reproducible models, "
        "standardised pipelines and actionable evidence.")
DETAIL = ("With an MSc in Epidemiology and fluency in Python, R and SQL, I work across real-world "
          "evidence, pharmacovigilance, clinical analytics and disease surveillance, from OMOP "
          "data engineering and causal inference to predictive ML and clinical NLP. Open to fully remote "
          "roles worldwide in health tech, pharma and global public health.")
ROLES = ["Epidemiologist", "Biostatistician", "Health Data Analyst", "Health Data Scientist",
         "RWE Analyst", "Pharmacovigilance", "Clinical NLP / ML", "Public Health & M&E"]

SKILLS = [
    ("Epidemiology & biostatistics",
     "Cohort design, survival analysis, survey-weighted models, competing risks, Bayesian hierarchical models."),
    ("Real-world evidence & causal inference",
     "Target trial emulation, propensity scores, IPTW, AIPW, overlap weights, E-values."),
    ("Pharmacovigilance",
     "FAERS case processing, disproportionality analysis (PRR, ROR, BCPNN, EBGM), signal evaluation."),
    ("Health data standards & OMOP",
     "OMOP CDM (SQL ETL, vocabulary mapping, data-quality checks), HL7 FHIR R4, ICD-10, SNOMED CT, RxNorm, LOINC, MedDRA."),
    ("Machine learning & clinical NLP",
     "scikit-learn, LightGBM, transformers (Bio_ClinicalBERT), NER, semantic retrieval with FAISS."),
    ("Surveillance & spatial epidemiology",
     "Outbreak detection (Farrington), forecasting, Moran's I and LISA, BYM2 small-area models."),
    ("Languages & engineering",
     "Python, R (tidyverse, survival, survey), SQL (DuckDB), Git, Docker, pytest and testthat."),
    ("Reproducibility",
     "Pinned dependencies, checksum-verified data, automated tests and clean Docker builds for every project."),
]

ABOUT_PARAGRAPHS = [
    "I am an epidemiologist and health data scientist with an MSc in Epidemiology, based in Lagos, "
    "Nigeria, and working remotely with teams worldwide.",
    "My work sits where epidemiological reasoning meets modern data engineering. I design studies "
    "the way an epidemiologist would, with clear questions, careful cohort definitions and attention "
    "to bias and confounding, and I build them the way a data engineer would: version-controlled, "
    "tested and reproducible from raw data to final figure.",
    "My portfolio covers the full range of health data work: survival analysis of national survey "
    "data, conversion of raw EHR data into the OMOP Common Data Model and causal inference on OMOP data, drug safety "
    "signal detection in FDA adverse-event reports, clinical NLP on HL7 FHIR records, clinical trial "
    "matching, Bayesian disease mapping and outbreak surveillance for Nigeria.",
    "Every project uses public data (real-world data, plus synthetic EHR records where patient "
    "privacy requires it), reports its limitations plainly, and can be reproduced end to end with Docker.",
]
HOW_I_WORK = [
    ("No placeholder numbers", "Every result comes from an end-to-end run on public datasets."),
    ("Bias-aware design", "Leakage, immortal time, confounding and reporting bias are designed out and tested for."),
    ("Reproducible by default", "Pinned data and dependencies, automated tests and Docker for every project."),
    ("Honest reporting", "Limitations, small samples and negative results are stated plainly."),
]

e = html.escape


def page(title: str, description: str, body: str, depth: int = 0, current: str = "") -> str:
    up = "../" * depth
    nav_items = [("Work", f"{up}index.html#work", "work"), ("About", f"{up}about.html", "about"),
                 ("GitHub", GITHUB, ""), ("Contact", f"mailto:{EMAIL}", "")]
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if key and key == current else ""}>{label}</a>'
        for label, href, key in nav_items)
    full_title = f"{title} | {NAME}" if title != NAME else f"{NAME} | {TITLE}"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(description)}">
<meta name="author" content="{e(NAME)}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE_URL}/{PHOTO}">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}assets/css/style.css">
</head>
<body>
<header class="site-header"><div class="wrap">
<a class="brand" href="{up}index.html">{e(NAME)}</a>
<nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-footer"><div class="wrap">
<span>&copy; 2026 {e(NAME)}</span>
<span><a href="mailto:{EMAIL}">{EMAIL}</a> &middot; <a href="{GITHUB}">GitHub</a></span>
</div></footer>
</body>
</html>
"""


def action_buttons(depth: int = 0) -> str:
    up = "../" * depth
    buttons = [f'<a class="btn primary" href="{up}index.html#work">View my work</a>',
               f'<a class="btn" href="mailto:{EMAIL}">Email me</a>',
               f'<a class="btn" href="{GITHUB}">GitHub</a>']
    if LINKEDIN:
        buttons.append(f'<a class="btn" href="{LINKEDIN}">LinkedIn</a>')
    if CV_FILE:
        buttons.append(f'<a class="btn" href="{up}{CV_FILE}">Download CV</a>')
    return '<div class="actions">' + "".join(buttons) + "</div>"


def index() -> str:
    cards = "".join(f"""
<a class="card" href="projects/{p['slug']}.html">
  <div class="area">{e(p['area'])}</div>
  <h3>{e(p['title'])}</h3>
  <p>{e(p['summary'])}</p>
  <div class="stat"><strong>{e(p['headline_stat'])}</strong><span>{e(p['headline_label'])}</span></div>
</a>""" for p in PROJECTS)
    roles = "".join(f"<li>{e(r)}</li>" for r in ROLES)
    skills = "".join(f'<div class="skill"><h3>{e(h)}</h3><p>{e(t)}</p></div>' for h, t in SKILLS)
    body = f"""
<div class="wrap">
<section class="hero">
  <div class="hero-head">
    <img class="avatar" src="{PHOTO}" alt="Photo of {e(NAME)}" width="132" height="132">
    <div>
      <h1>{e(NAME)}</h1>
      <p class="title">{e(TITLE)}</p>
    </div>
  </div>
  <p class="lead">{e(LEAD)}</p>
  <p class="detail">{e(DETAIL)}</p>
  <ul class="tags" aria-label="Roles">{roles}</ul>
  {action_buttons()}
</section>
<section id="work">
  <h2>Selected work</h2>
  <p class="section-intro">Nine end-to-end projects on public health data, from national surveys and FDA reports to EHR and synthetic patient records. Each one is tested, reproducible with Docker and open on GitHub.</p>
  <div class="grid">{cards}</div>
</section>
<section id="skills">
  <h2>Skills</h2>
  <p class="section-intro">What the projects above demonstrate.</p>
  <div class="skills">{skills}</div>
</section>
</div>"""
    return page(NAME, f"{NAME}, {TITLE}. {LEAD}", body, current="work")


def about() -> str:
    paras = "".join(f"<p>{e(t)}</p>" for t in ABOUT_PARAGRAPHS)
    how = "".join(f"<li><strong>{e(h)}:</strong> {e(t)}</li>" for h, t in HOW_I_WORK)
    body = f"""
<div class="wrap">
<section class="about prose">
  <img class="avatar avatar-lg" src="{PHOTO}" alt="Photo of {e(NAME)}" width="200" height="200">
  <h1>About me</h1>
  {paras}
  <h2>How I work</h2>
  <ul>{how}</ul>
  <h2>Get in touch</h2>
  <p>I am open to fully remote roles in health tech, pharma and global public health. The best way to reach me is by email at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  {action_buttons()}
</section>
</div>"""
    return page("About", f"About {NAME}: {TITLE}, MSc Epidemiology, based in Lagos and working remotely.",
                body, current="about")


def project_page(i: int) -> str:
    p = PROJECTS[i]
    prev_p = PROJECTS[i - 1] if i > 0 else None
    next_p = PROJECTS[i + 1] if i < len(PROJECTS) - 1 else None
    approach = "".join(f"<li>{e(a)}</li>" for a in p["approach"])
    results = "".join(f"<li>{e(r)}</li>" for r in p["results"])
    stack = "".join(f"<li>{e(s)}</li>" for s in p["stack"])
    extra = ""
    if p.get("extra_image"):
        extra = (f'<figure><img src="../assets/img/{p["extra_image"]}" alt="{e(p["extra_image_alt"])}" '
                 f'loading="lazy"><figcaption>{e(p["extra_image_alt"])}</figcaption></figure>')
    pager = '<nav class="pager" aria-label="More projects">'
    pager += (f'<a href="{prev_p["slug"]}.html"><small>&larr; Previous</small>{e(prev_p["title"])}</a>'
              if prev_p else "<span></span>")
    pager += (f'<a href="{next_p["slug"]}.html" style="text-align:right"><small>Next &rarr;</small>'
              f'{e(next_p["title"])}</a>' if next_p else "<span></span>")
    pager += "</nav>"
    repo = f"{GITHUB}/{p['slug']}"
    body = f"""
<div class="wrap">
<article class="case">
  <a class="back" href="../index.html#work">&larr; All projects</a>
  <h1>{e(p['title'])}</h1>
  <p class="summary">{e(p['summary'])}</p>
  <div class="facts">
    <div class="fact"><h2>Question</h2><p>{e(p['question'])}</p></div>
    <div class="fact"><h2>Data</h2><p>{e(p['data'])}</p></div>
    <div class="fact"><h2>Headline</h2><p><strong>{e(p['headline_stat'])}</strong> {e(p['headline_label'])}</p></div>
  </div>
  <figure><img src="../assets/img/{p['image']}" alt="{e(p['image_alt'])}"><figcaption>{e(p['image_alt'])}</figcaption></figure>
  <div class="prose">
    <h2>Approach</h2>
    <ul>{approach}</ul>
    <h2>Results</h2>
    <ul>{results}</ul>
    {extra}
    <h2>Tools</h2>
    <ul class="stack">{stack}</ul>
    <h2>Engineering</h2>
    <p>{e(p['engineering'])}</p>
    <p><a class="btn primary" href="{repo}">View the code on GitHub</a></p>
  </div>
  {pager}
</article>
</div>"""
    return page(p["title"], p["summary"], body, depth=1)


def not_found() -> str:
    body = """
<div class="wrap"><section class="about prose">
<h1>Page not found</h1>
<p>That page does not exist. <a href="/index.html">Go to the home page</a>.</p>
</section></div>"""
    return page("Page not found", "Page not found.", body)


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="14" fill="#0f6e6e"/>
<text x="32" y="42" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="28" font-weight="700" fill="#ffffff" text-anchor="middle">NE</text>
</svg>
"""


def main() -> None:
    (ROOT / "index.html").write_text(index(), encoding="utf-8")
    (ROOT / "about.html").write_text(about(), encoding="utf-8")
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    (ROOT / "assets" / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    (ROOT / "projects").mkdir(exist_ok=True)
    for i, p in enumerate(PROJECTS):
        (ROOT / "projects" / f"{p['slug']}.html").write_text(project_page(i), encoding="utf-8")
    print(f"built index, about, 404 and {len(PROJECTS)} project pages")


if __name__ == "__main__":
    main()
