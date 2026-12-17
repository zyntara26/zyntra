#!/usr/bin/env python3
"""Prepare the existing Zyntara static website for Render without overwriting source HTML."""
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public"
ASSETS = ROOT / "assets"
PUBLIC.mkdir(exist_ok=True)

HERO = """<!-- ZYNTARA PREMIUM HERO -->
<section class="zy-hero"><div class="zy-container zy-hero-grid">
<div><span class="zy-eyebrow">DIGITAL GROWTH · AI · CREATIVE MEDIA</span>
<h1 class="zy-display">Make your next move<br>your best one.</h1>
<p class="zy-copy">We bring digital experiences, intelligent systems and compelling content together to help ambitious businesses move forward.</p>
<div class="zy-hero-actions"><a class="zy-button" href="contact.html">Start a project ↗</a><a class="zy-button zy-button-secondary" href="work.html">Explore our work</a></div></div>
<img class="zy-hero-art" src="assets/images/hero-sculpture.svg" alt="Abstract sculptural form representing design and technology"></div></section>"""

MEDIA = """<section class="zy-section zy-section-white"><div class="zy-container">
<div class="zy-section-head"><span class="zy-eyebrow">CREATIVE MEDIA STUDIO</span><h2 class="zy-heading">Stories worth staying for.</h2>
<p class="zy-copy">From the first cut to the final campaign, we make video content with a clear point of view—and help it find the right audience.</p></div>
<div class="zy-grid-2">
<article class="zy-feature"><img src="assets/images/creative-showreel.svg" alt="Cinematic creative media preview"><div class="zy-feature-body"><span class="zy-eyebrow">01 / VIDEO EDITING</span><h3>Give every frame a purpose.</h3><p>YouTube videos, reels, cinematic edits, product films and motion graphics shaped around your story.</p><a href="video-editing.html">Explore video editing ↗</a></div></article>
<article class="zy-feature"><img src="assets/images/growth-system.svg" alt="Video distribution and growth illustration"><div class="zy-feature-body"><span class="zy-eyebrow">02 / VIDEO PROMOTION</span><h3>Take good content further.</h3><p>Video marketing, YouTube strategy and social campaigns designed around the audience you want to reach.</p><a href="video-promotion.html">Explore video promotion ↗</a></div></article>
</div></div></section>"""

CAPABILITIES = """<section class="zy-section"><div class="zy-container"><div class="zy-section-head">
<span class="zy-eyebrow">SELECTED CAPABILITIES</span><h2 class="zy-heading">Different disciplines. One thoughtful approach.</h2>
<p class="zy-copy">A clear view of the work we bring together—without invented client stories or unverified performance claims.</p></div>
<div class="zy-grid-3">
<article class="zy-feature"><img src="assets/images/digital-experience.svg" alt="Digital product interface illustration"><div class="zy-feature-body"><span class="zy-eyebrow">DIGITAL EXPERIENCES</span><h3>Digital places people love to use.</h3><p>Websites, applications and thoughtful online experiences.</p></div></article>
<article class="zy-feature"><img src="assets/images/ai-systems.svg" alt="AI automation system illustration"><div class="zy-feature-body"><span class="zy-eyebrow">AI &amp; AUTOMATION</span><h3>Technology that removes friction.</h3><p>Chatbots, voice agents and connected business workflows.</p></div></article>
<article class="zy-feature"><img src="assets/images/creative-showreel.svg" alt="Creative media illustration"><div class="zy-feature-body"><span class="zy-eyebrow">CREATIVE MEDIA</span><h3>Content with a point of view.</h3><p>Editing, motion and promotion for video-led brands.</p></div></article>
</div><div style="margin-top:30px"><a class="zy-button zy-button-secondary" href="work.html">Explore capabilities ↗</a></div></div></section>"""

def transform_html(path: Path, html: str) -> str:
    nl = chr(10)
    if "assets/css/apple.css" not in html:
        html = html.replace("</head>", '<link rel="stylesheet" href="assets/css/apple.css">' + nl + "</head>")
    if "assets/js/apple.js" not in html:
        html = html.replace("</body>", '<script src="assets/js/apple.js" defer></script>' + nl + "</body>")

    # These legacy forms displayed success states without transmitting data.
    html = re.sub(r'\s+onsubmit="[^"]*"', "", html, flags=re.I)

    html = re.sub(
        r'(<a\b[^>]*href="about\.html"[^>]*>About Us</a>)',
        lambda match: '<a href="work.html">Work</a>' + nl + match.group(1),
        html
    )
    footer_links = '<a href="work.html">Selected Work</a><a href="video-editing.html">Video Editing</a><a href="video-promotion.html">Video Promotion</a>'
    if 'href="privacy.html"' in html and 'href="video-editing.html"' not in html:
        html = re.sub(r'(<a\b[^>]*href="privacy\.html"[^>]*>)', footer_links + r'\1', html, count=1)

    if path.name == "index.html":
        start = html.find("<!-- 1. HERO SECTION")
        end = html.find("<!-- 2. COMPREHENSIVE SERVICES GRID", start)
        if start >= 0 and end > start:
            html = html[:start] + HERO + nl + html[end:]
        if "CREATIVE MEDIA STUDIO" not in html:
            at = html.find("<!-- 4. WHY ZYNTARA")
            if at >= 0:
                html = html[:at] + MEDIA + nl + html[at:]

    if path.name in ("index.html", "services.html"):
        start = html.find("<!-- 6. RESULTS THAT SPEAK")
        end = html.find("<!-- 8.", start)
        if start >= 0 and end > start:
            html = html[:start] + CAPABILITIES + nl + html[end:]

    return html

for source in ROOT.glob("*.html"):
    target = PUBLIC / source.name
    html = source.read_text(encoding="utf-8")
    target.write_text(transform_html(source, html), encoding="utf-8")

if ASSETS.exists():
    shutil.copytree(ASSETS, PUBLIC / "assets", dirs_exist_ok=True)

print(f"Prepared {len(list(PUBLIC.glob('*.html')))} HTML pages in {PUBLIC}")


# Publish the seven exact Google Stitch export pages after preparing legacy routes.
# Compressed artifacts keep this repository lightweight; Render publishes the
# decompressed HTML, while the original export remains reproducible in Git.
import gzip

STITCH_PAGES = ROOT / "stitch_pages"
STITCH_PAGE_MAP = {
    "index.html.gz": "index.html",
    "services.html.gz": "services.html",
    "work.html.gz": "work.html",
    "video-editing.html.gz": "video-editing.html",
    "video-promotion.html.gz": "video-promotion.html",
    "about.html.gz": "about.html",
}

for archive_name, page_name in STITCH_PAGE_MAP.items():
    archive_path = STITCH_PAGES / archive_name
    if not archive_path.is_file():
        raise FileNotFoundError(f"Missing Stitch export page: {archive_path}")
    page_html = gzip.decompress(archive_path.read_bytes()).decode("utf-8")
    (PUBLIC / page_name).write_text(page_html, encoding="utf-8")

print("Applied Google Stitch warm-earthy redesign to 7 Zyntra pages")

# The contact bundle is stored as binary parts to avoid an oversized API upload;
# reassemble the original byte stream before decompression.
contact_archive = b"".join(
    (STITCH_PAGES / f"contact.gz.part{index:02d}").read_bytes()
    for index in range(3)
)
contact_html = gzip.decompress(contact_archive).decode("utf-8")
(PUBLIC / "contact.html").write_text(contact_html, encoding="utf-8")


# Add a consistent portfolio-style systems layer to every public page.
# The visual chart is an illustrative measurement model, never a claim about
# Zyntra's own traffic, conversion rates, or client performance.
SYSTEM_COPY = {
    "index.html": (
        "A connected system for meaningful digital growth",
        "Web experiences, discoverability, campaigns and automation work best when they share one clear operating model."
    ),
    "services.html": (
        "Capabilities that work better together",
        "Bring engineering, search, acquisition and automation into one connected delivery plan."
    ),
    "work.html": (
        "How capabilities become working systems",
        "A clear path connects the brief, the build, the launch and the learning that follows."
    ),
    "about.html": (
        "A delivery model built around clarity",
        "Every engagement moves through visible decisions, practical execution and transparent measurement."
    ),
    "contact.html": (
        "A clear first step. A considered next move.",
        "Once you share the brief, we clarify the goal, define the scope and map a practical way forward."
    ),
    "video-editing.html": (
        "Creative production, connected to the bigger picture",
        "Story, edit, delivery and review stay connected from the first brief to the final asset."
    ),
    "video-promotion.html": (
        "Distribution is a system, not a single post",
        "Creative, audience, channel and measurement work together to guide each campaign iteration."
    ),
}

SYSTEM_SECTION = """
<section class="zy-system-section" data-zy-system-section aria-labelledby="zy-system-title">
  <div class="zy-container">
    <div class="zy-system-intro">
      <span class="zy-eyebrow">THE ZYNTRA SYSTEM</span>
      <h2 class="zy-heading" id="zy-system-title">__TITLE__</h2>
      <p class="zy-copy">__DESCRIPTION__</p>
    </div>
    <div class="zy-system-grid">
      <article class="zy-system-panel zy-architecture">
        <div class="zy-panel-topline"><span>01 / CONNECTED ARCHITECTURE</span><span>OPERATING MODEL</span></div>
        <div class="zy-architecture-flow" role="img" aria-label="A connected system linking audience touchpoints, digital experiences, automation and measurement">
          <div class="zy-architecture-node"><span class="zy-node-index">A</span><strong>Audience</strong><small>Search · Social · Direct</small></div>
          <div class="zy-flow-connector" aria-hidden="true">→</div>
          <div class="zy-architecture-node zy-node-primary"><span class="zy-node-index">B</span><strong>Experience</strong><small>Websites · Apps · Content</small></div>
          <div class="zy-flow-connector" aria-hidden="true">→</div>
          <div class="zy-architecture-node"><span class="zy-node-index">C</span><strong>Systems</strong><small>AI · APIs · Automation</small></div>
          <div class="zy-flow-connector" aria-hidden="true">→</div>
          <div class="zy-architecture-node"><span class="zy-node-index">D</span><strong>Learning</strong><small>Analytics · Insights · Iteration</small></div>
        </div>
        <p class="zy-panel-note">A conceptual architecture. The right components are selected for each project.</p>
      </article>
      <article class="zy-system-panel zy-analytics">
        <div class="zy-panel-topline"><span>02 / MEASUREMENT MODEL</span><span>ILLUSTRATIVE</span></div>
        <div class="zy-chart-heading"><strong>Signals over time</strong><span>Conceptual view</span></div>
        <svg class="zy-chart" viewBox="0 0 640 220" role="img" aria-label="Illustrative chart showing how visibility, engagement and qualified actions can be measured over time">
          <g class="zy-chart-grid"><path d="M42 22H620M42 66H620M42 110H620M42 154H620M42 198H620"/><path d="M42 22V198M186 22V198M330 22V198M474 22V198M620 22V198"/></g>
          <path class="zy-chart-line zy-line-one" d="M42 162 C92 155 110 132 160 140 S236 112 282 119 S354 86 400 98 S492 60 540 73 S590 42 620 48"/>
          <path class="zy-chart-line zy-line-two" d="M42 177 C95 169 116 176 160 159 S236 151 282 144 S354 128 400 136 S492 104 540 112 S590 89 620 93"/>
          <path class="zy-chart-line zy-line-three" d="M42 190 C96 184 115 188 160 181 S236 174 282 168 S354 159 400 164 S492 145 540 150 S590 130 620 134"/>
        </svg>
        <div class="zy-chart-legend"><span><i class="zy-legend-one"></i>Visibility</span><span><i class="zy-legend-two"></i>Engagement</span><span><i class="zy-legend-three"></i>Qualified actions</span></div>
        <p class="zy-panel-note">Illustrative only — reporting uses real connected analytics and agreed project goals.</p>
      </article>
    </div>
    <div class="zy-pipeline-panel">
      <div class="zy-panel-topline"><span>03 / DELIVERY PIPELINE</span><span>FROM BRIEF TO IMPROVEMENT</span></div>
      <div class="zy-pipeline">
        <div class="zy-pipeline-step"><span>01</span><strong>Discover</strong><small>Goals &amp; context</small></div>
        <div class="zy-pipeline-step"><span>02</span><strong>Architect</strong><small>Scope &amp; system</small></div>
        <div class="zy-pipeline-step"><span>03</span><strong>Create</strong><small>Design &amp; build</small></div>
        <div class="zy-pipeline-step"><span>04</span><strong>Connect</strong><small>Tools &amp; data</small></div>
        <div class="zy-pipeline-step"><span>05</span><strong>Validate</strong><small>QA &amp; launch</small></div>
        <div class="zy-pipeline-step"><span>06</span><strong>Improve</strong><small>Learn &amp; refine</small></div>
      </div>
    </div>
  </div>
</section>
"""

for page in PUBLIC.glob("*.html"):
    if page.name in {"privacy.html", "terms.html"}:
        continue
    html = page.read_text(encoding="utf-8")
    if "data-zy-system-section" in html or "</main>" not in html:
        continue
    title, description = SYSTEM_COPY.get(
        page.name,
        ("A clear path from idea to impact",
         "A thoughtful process connects the right strategy, delivery and measurement for each engagement.")
    )
    section = SYSTEM_SECTION.replace("__TITLE__", title).replace("__DESCRIPTION__", description)
    head, tail = html.rsplit("</main>", 1)
    page.write_text(head + section + "</main>" + tail, encoding="utf-8")

print("Applied connected architecture, illustrative analytics and delivery pipelines across public pages")
