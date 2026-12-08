#!/usr/bin/env python3
"""
Zyntra Static Website Generator
Generates clean, accessible, multi-page static HTML without external stock imagery,
purple gradients, pill shapes, fabricated reviews/metrics, or animation clutter.
Outputs identically to both project root and ./public/.
"""

import html
import json
import os
import shutil
from urllib.parse import urlsplit
from site_data import EMAIL, SERVICE_PAGES

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PUBLIC_DIR = os.path.join(BASE_DIR, "public")

# Set this once the user connects their custom domain (e.g. "https://zyntra.com")
CUSTOM_DOMAIN = ""

SVG_CHEVRON = '<svg class="w-4 h-4 shrink-0" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M5.23 7.21a.75.75 0 011.06.02L10 11.168l3.71-3.938a.75.75 0 111.08 1.04l-4.25 4.5a.75.75 0 01-1.08 0l-4.25-4.5a.75.75 0 01.02-1.06z" clip-rule="evenodd"/></svg>'
SVG_ARROW = '<svg class="w-4 h-4 shrink-0" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M3 10a.75.75 0 01.75-.75h10.638L10.23 5.29a.75.75 0 111.04-1.08l5.5 5.25a.75.75 0 010 1.08l-5.5 5.25a.75.75 0 11-1.04-1.08l4.158-3.96H3.75A.75.75 0 013 10z" clip-rule="evenodd"/></svg>'
SVG_MAIL = '<svg class="w-4 h-4 shrink-0" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M3 4a2 2 0 00-2 2v1.161l8.441 4.221a1.25 1.25 0 001.118 0L19 7.162V6a2 2 0 00-2-2H3z"/><path d="M19 8.839l-7.77 3.885a2.75 2.75 0 01-2.46 0L1 8.839V14a2 2 0 002 2h14a2 2 0 002-2V8.839z"/></svg>'
SVG_CHECK = '<svg class="w-4 h-4 shrink-0 text-sky-400 mt-0.5" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M16.704 4.153a.75.75 0 01.143 1.052l-8 10.5a.75.75 0 01-1.127.075l-4.5-4.5a.75.75 0 011.06-1.06l3.894 3.893 7.48-9.817a.75.75 0 011.05-.143z" clip-rule="evenodd"/></svg>'
SVG_MENU = '<svg class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M4 6h16M4 12h16M4 18h16"/></svg>'

MAILTO_GENERAL = f"mailto:{EMAIL}?subject=Project%20Inquiry%20-%20Zyntra"


def esc(text):
    return html.escape(text, quote=True)


SERVICE_ART = {
    "web-development.html": "web",
    "app-development.html": "app",
    "seo-services.html": "search",
    "geo-services.html": "geo",
    "aeo-services.html": "answers",
    "digital-marketing.html": "social",
    "meta-ads.html": "meta",
    "google-ads.html": "google",
    "ai-solutions.html": "automation",
    "ai-chatbots-voice.html": "conversation",
}

PAGE_ART = {
    "services.html": "services",
    "about.html": "studio",
    "clients.html": "partnership",
    "insights.html": "editorial",
    "contact.html": "contact",
    "privacy.html": "privacy",
    "terms.html": "terms",
    "404.html": "not-found",
}

ARTWORKS = {
    "web": '<path d="M48 239 190 92l66 37-138 148Z" fill="#2458c6"/><path d="m118 275 138-146 111 64-137 147Z" fill="#17202d"/><path d="m190 92 64-31 109 62-107 31Z" fill="#d6dfeb"/><path d="m86 238 105-111m64 42 91 52" fill="none" stroke="#fff" stroke-width="3" opacity=".8"/><circle cx="344" cy="232" r="14" fill="#f3bf62"/>',
    "app": '<rect x="64" y="72" width="225" height="190" rx="4" fill="#17202d"/><rect x="88" y="96" width="178" height="142" fill="#f5f7fa"/><path d="M110 126h82m-82 19h130m-130 19h98" stroke="#a9b5c5" stroke-width="5" stroke-linecap="round"/><path d="M232 197h102v83H232z" fill="#2458c6"/><path d="m255 239 18 17 37-42" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M82 280h145" stroke="#a9b5c5" stroke-width="4"/>',
    "search": '<circle cx="205" cy="161" r="101" fill="#2458c6"/><circle cx="205" cy="161" r="61" fill="none" stroke="#fff" stroke-width="5" opacity=".85"/><path d="m254 211 84 78" stroke="#17202d" stroke-width="20" stroke-linecap="square"/><path d="M105 161h200M205 61v200" stroke="#dce7ff" stroke-width="2" opacity=".8"/><circle cx="205" cy="161" r="10" fill="#f3bf62"/>',
    "geo": '<path d="M72 248a147 147 0 0 1 294 0" fill="none" stroke="#17202d" stroke-width="16"/><path d="M116 248a103 103 0 0 1 206 0" fill="none" stroke="#2458c6" stroke-width="13"/><path d="M163 248a56 56 0 0 1 112 0" fill="none" stroke="#aab6c6" stroke-width="10"/><circle cx="219" cy="248" r="11" fill="#f3bf62"/><path d="m91 90 74 47m192-54-73 55" stroke="#17202d" stroke-width="3"/><circle cx="91" cy="90" r="9" fill="#2458c6"/><circle cx="357" cy="83" r="9" fill="#2458c6"/>',
    "answers": '<path d="M82 78h230l48 48v150H82Z" fill="#fff" stroke="#17202d" stroke-width="5"/><path d="M312 78v52h48" fill="#dce7ff" stroke="#17202d" stroke-width="5"/><path d="M121 163h155M121 190h120M121 217h176" stroke="#aab6c6" stroke-width="8" stroke-linecap="square"/><path d="m122 116 13 13 25-29" fill="none" stroke="#2458c6" stroke-width="7" stroke-linecap="square" stroke-linejoin="miter"/><path d="M276 263h54" stroke="#f3bf62" stroke-width="8"/>',
    "social": '<path d="M68 82h210v130H168l-48 42v-42H68Z" fill="#17202d"/><path d="M182 150h200v122H284l-43 38v-38h-59Z" fill="#2458c6"/><path d="M105 126h118m-118 24h76" stroke="#dce7ff" stroke-width="7" stroke-linecap="square"/><path d="M220 191h122m-122 23h82" stroke="#fff" stroke-width="7" stroke-linecap="square"/><circle cx="344" cy="91" r="10" fill="#f3bf62"/>',
    "meta": '<path d="m69 250 98-151 81 50-98 151Z" fill="#2458c6"/><path d="m184 286 92-139 80 49-92 139Z" fill="#17202d"/><path d="m264 92 64-37 79 49-64 37Z" fill="#d6dfeb"/><path d="M73 283c56-70 78-62 112-31 33 30 56 13 85-31 31-47 62-57 114-38" fill="none" stroke="#f3bf62" stroke-width="8"/><circle cx="73" cy="283" r="10" fill="#f3bf62"/><circle cx="384" cy="183" r="10" fill="#f3bf62"/>',
    "google": '<path d="M65 260h83V126H65Zm112 0h83V83h-83Zm112 0h83V157h-83Z" fill="#17202d"/><path d="M65 126h83v134H65Z" fill="#2458c6"/><path d="M177 83h83v177h-83Z" fill="#d6dfeb"/><path d="M289 157h83v103h-83Z" fill="#2458c6"/><path d="M73 294h295" stroke="#aab6c6" stroke-width="5"/><path d="M91 103 196 57l112 40" fill="none" stroke="#f3bf62" stroke-width="7"/>',
    "automation": '<path d="M88 240c0-48 34-82 79-82h67m0 0-35-35m35 35-35 35m105-84c45 0 80 34 80 80s-35 80-80 80h-72" fill="none" stroke="#17202d" stroke-width="11" stroke-linecap="square" stroke-linejoin="miter"/><circle cx="88" cy="240" r="25" fill="#2458c6"/><circle cx="235" cy="158" r="32" fill="#dce7ff" stroke="#2458c6" stroke-width="7"/><circle cx="304" cy="239" r="25" fill="#f3bf62"/><path d="M235 190v50h69" fill="none" stroke="#2458c6" stroke-width="7"/>',
    "conversation": '<path d="M72 102h238v120H187l-52 45v-45H72Z" fill="#2458c6"/><path d="M182 175h208v108H281l-44 39v-39h-55Z" fill="#17202d"/><path d="M111 147h142m-142 24h94" stroke="#fff" stroke-width="7" stroke-linecap="square"/><circle cx="229" cy="225" r="6" fill="#f3bf62"/><circle cx="252" cy="225" r="6" fill="#f3bf62"/><circle cx="275" cy="225" r="6" fill="#f3bf62"/>',
    "services": '<path d="M54 247 142 93l82 47-87 153Z" fill="#2458c6"/><path d="m160 292 91-151 86 50-88 151Z" fill="#17202d"/><path d="m260 110 66-50 93 56-68 51Z" fill="#d6dfeb"/><path d="M77 258h284" stroke="#f3bf62" stroke-width="7"/><circle cx="350" cy="93" r="12" fill="#f3bf62"/>',
    "studio": '<path d="M73 250V110l122-57 122 57v140" fill="none" stroke="#17202d" stroke-width="9" stroke-linejoin="miter"/><path d="M112 250V133l83-39 83 39v117" fill="#dce7ff" stroke="#2458c6" stroke-width="7"/><path d="M153 250v-74h83v74" fill="#fff" stroke="#17202d" stroke-width="6"/><path d="M59 268h290" stroke="#17202d" stroke-width="8"/><circle cx="317" cy="78" r="12" fill="#f3bf62"/>',
    "partnership": '<path d="M55 228h102l50-91h82l48 91h72" fill="none" stroke="#17202d" stroke-width="12" stroke-linecap="square"/><path d="M80 276h82l45-77h83l45 77h50" fill="none" stroke="#2458c6" stroke-width="9"/><circle cx="55" cy="228" r="13" fill="#f3bf62"/><circle cx="389" cy="228" r="13" fill="#f3bf62"/><rect x="190" y="55" width="40" height="40" fill="#dce7ff" stroke="#2458c6" stroke-width="5"/>',
    "editorial": '<path d="M83 78h226l40 41v173H83Z" fill="#fff" stroke="#17202d" stroke-width="5"/><path d="M309 78v45h40" fill="#dce7ff" stroke="#17202d" stroke-width="5"/><path d="M119 151h178m-178 26h143m-143 26h166m-166 26h118" stroke="#aab6c6" stroke-width="7" stroke-linecap="square"/><path d="M119 118h80" stroke="#2458c6" stroke-width="8"/><circle cx="299" cy="259" r="15" fill="#f3bf62"/>',
    "contact": '<path d="M75 80h252v144H184l-62 54v-54H75Z" fill="#17202d"/><path d="M110 123h160m-160 29h112" stroke="#dce7ff" stroke-width="8" stroke-linecap="square"/><path d="M264 248c46 0 83-37 83-83" fill="none" stroke="#2458c6" stroke-width="10"/><circle cx="347" cy="165" r="14" fill="#f3bf62"/><path d="m340 101 37 37m0-37-37 37" stroke="#aab6c6" stroke-width="5"/>',
    "privacy": '<path d="M219 51 346 98v89c0 76-55 127-127 163-72-36-127-87-127-163V98Z" fill="#dce7ff" stroke="#17202d" stroke-width="7"/><path d="M219 95 303 126v59c0 48-32 84-84 113-52-29-84-65-84-113v-59Z" fill="#2458c6"/><path d="m180 186 26 26 54-61" fill="none" stroke="#fff" stroke-width="11" stroke-linecap="square" stroke-linejoin="miter"/>',
    "terms": '<path d="M94 62h202l48 49v210H94Z" fill="#fff" stroke="#17202d" stroke-width="6"/><path d="M296 62v53h48" fill="#dce7ff" stroke="#17202d" stroke-width="6"/><path d="M132 152h166m-166 29h166m-166 29h122m-122 56h166" stroke="#aab6c6" stroke-width="8" stroke-linecap="square"/><path d="M132 239h82" stroke="#2458c6" stroke-width="8"/>',
    "not-found": '<path d="M54 159h111l36-56h82l31 56h111" fill="none" stroke="#aab6c6" stroke-width="12" stroke-linecap="square"/><path d="M54 217h93m188 0h90" fill="none" stroke="#2458c6" stroke-width="12" stroke-linecap="square"/><path d="m166 217 35-56m82 0 33 56" fill="none" stroke="#17202d" stroke-width="8"/><circle cx="240" cy="217" r="15" fill="#f3bf62"/>',
}


def art_markup(key, class_name="page-art"):
    visual = ARTWORKS[key]
    return f'''<div class="{class_name}" aria-hidden="true">
  <svg class="brand-art" viewBox="0 0 440 340" xmlns="http://www.w3.org/2000/svg" focusable="false">
    <rect x="6" y="6" width="428" height="328" rx="6" fill="#f2f5f9"/>
    <path d="M30 302H410M30 38H410" stroke="#dbe2eb" stroke-width="1"/>
    <g class="art-orbit">{visual}</g>
    <path class="art-trace" pathLength="100" d="M28 318H412" fill="none" stroke="#2458c6" stroke-width="2" opacity=".55"/>
  </svg>
</div>'''


def inject_page_art(main_html, slug):
    theme = PAGE_ART.get(slug)
    if not theme:
        return main_html
    start = main_html.find("<section")
    end = main_html.find(">", start)
    if start < 0 or end < 0:
        return main_html
    section_open = main_html[start:end + 1]
    if 'class="' in section_open:
        section_open = section_open.replace('class="', 'class="site-hero ', 1)
    else:
        section_open = section_open.replace(">", ' class="site-hero">', 1)
    visual = art_markup(theme)
    return main_html[:start] + section_open + visual + main_html[end + 1:]


def configured_domain():
    if not CUSTOM_DOMAIN:
        return ""
    parsed = urlsplit(CUSTOM_DOMAIN.strip())
    if (
        parsed.scheme.lower() != "https"
        or not parsed.netloc
        or parsed.path not in ("", "/")
        or parsed.query
        or parsed.fragment
        or parsed.username
        or parsed.password
    ):
        raise ValueError("CUSTOM_DOMAIN must be the HTTPS origin only, such as https://example.com")
    return f"https://{parsed.netloc.lower()}"


def head_block(title, description, slug, page_schema=None):
    canonical_tag = ""
    og_url_tag = ""
    clean_domain = configured_domain()
    if clean_domain:
        page_url = f"{clean_domain}/" if slug == "index.html" else f"{clean_domain}/{slug}"
        canonical_tag = f'  <link rel="canonical" href="{esc(page_url)}">\n'
        og_url_tag = f'  <meta property="og:url" content="{esc(page_url)}">\n'

    organization = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "Zyntra",
        "email": EMAIL,
    }
    if clean_domain:
        organization["url"] = clean_domain
        organization["@id"] = f"{clean_domain}/#organization"
        organization["logo"] = f"{clean_domain}/assets/images/logo-icon.png"
    schemas = [organization]
    if page_schema:
        schemas.append(page_schema)
    structured_data = json.dumps(schemas, ensure_ascii=False).replace("<", "\\u003c")
    robots_value = "noindex,follow" if slug == "404.html" or not clean_domain else "index,follow"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="robots" content="{robots_value}">
{canonical_tag}  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Zyntra">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
{og_url_tag}  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <script type="application/ld+json">{structured_data}</script>
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="assets/images/favicon-32.png">
  <link rel="icon" type="image/png" sizes="240x240" href="assets/images/logo-icon.png">
  <link rel="apple-touch-icon" sizes="180x180" href="assets/images/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/custom.css">
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      darkMode: 'class',
      theme: {{
        extend: {{
          fontFamily: {{
            sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
            mono: ['Inter', 'system-ui', '-apple-system', 'sans-serif']
          }}
        }}
      }}
    }};
  </script>
  <style>
    html, body {{ background-color: #FFFFFF; color: #17202D; }}
    body {{ font-family: 'Inter', system-ui, -apple-system, sans-serif; }}
  </style>
</head>"""


def nav_link_class(active_id, item_id):
    if active_id == item_id:
        return "px-3 py-2 text-sm font-semibold text-white bg-slate-800 border border-slate-700 rounded-md"
    return "px-3 py-2 text-sm font-medium text-slate-300 hover:text-white hover:bg-slate-800/70 rounded-md transition-colors"


def mobile_link_class(active_id, item_id):
    if active_id == item_id:
        return "block px-3 py-2.5 text-sm font-semibold text-white bg-slate-800 border border-slate-700 rounded-md"
    return "block px-3 py-2.5 text-sm font-medium text-slate-300 hover:text-white hover:bg-slate-800 rounded-md transition-colors"


def header_block(active_id):
    dropdown_items = "\n".join(
        f'''<a href="{s['slug']}" class="service-menu-link">
          <span>{esc(s['name'])}</span><small>{esc(s['short_desc'])}</small>
        </a>'''
        for s in SERVICE_PAGES
    )
    mobile_service_links = "\n".join(
        f'<a href="{s["slug"]}">{esc(s["name"])}</a>' for s in SERVICE_PAGES
    )
    return f"""<header class="site-header">
  <div class="site-header-inner">
    <a class="wordmark" href="index.html" aria-label="Zyntra home">Zyntra</a>
    <nav class="desktop-nav" aria-label="Primary navigation">
      <a href="index.html">Home</a>
      <a href="about.html">About</a>
      <div class="services-nav">
        <a href="services.html" aria-haspopup="true">Services</a>
        <div class="service-menu">{dropdown_items}<a class="service-menu-all" href="services.html">All services</a></div>
      </div>
      <a href="insights.html">Insights</a>
      <a href="contact.html">Contact</a>
    </nav>
    <a class="button button-primary header-cta" href="contact.html#inquiry-form">Discuss your project</a>
    <button type="button" id="mobile-menu-toggle" class="mobile-menu-toggle" aria-expanded="false" aria-controls="mobile-nav-drawer" aria-label="Open navigation">Menu</button>
  </div>
  <nav id="mobile-nav-drawer" class="mobile-nav hidden" aria-label="Mobile navigation">
    <a href="index.html">Home</a><a href="about.html">About</a>
    <button type="button" id="mobile-services-toggle" aria-expanded="false" aria-controls="mobile-services-list">Services</button>
    <div id="mobile-services-list" class="mobile-service-list hidden"><a href="services.html">All services</a>{mobile_service_links}</div>
    <a href="insights.html">Insights</a><a href="contact.html">Contact</a>
  </nav>
</header>"""


def footer_block():
    return f"""<footer class="site-footer bg-[#080B12] border-t border-slate-800 mt-auto">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 pb-10 border-b border-slate-800">
      <div class="space-y-4">
        <a href="index.html" class="wordmark">Zyntra</a>
        <p class="text-sm text-slate-400 leading-relaxed">
          Zyntra builds business websites, custom web applications, technical SEO foundations, and paid search campaigns with direct, practical execution.
        </p>
      </div>

      <div>
        <h3 class="text-sm font-semibold text-white uppercase tracking-wider mb-4">Services</h3>
        <ul class="space-y-2.5 text-sm text-slate-400">
          <li><a href="web-development.html" class="hover:text-white transition-colors">Website Development</a></li>
          <li><a href="app-development.html" class="hover:text-white transition-colors">Application Development</a></li>
          <li><a href="seo-services.html" class="hover:text-white transition-colors">SEO Services</a></li>
          <li><a href="geo-services.html" class="hover:text-white transition-colors">GEO Services</a></li>
          <li><a href="aeo-services.html" class="hover:text-white transition-colors">AEO Services</a></li>
          <li><a href="digital-marketing.html" class="hover:text-white transition-colors">Social Media Marketing</a></li>
          <li><a href="meta-ads.html" class="hover:text-white transition-colors">Meta Ads</a></li>
          <li><a href="google-ads.html" class="hover:text-white transition-colors">Google Ads</a></li>
          <li><a href="ai-solutions.html" class="hover:text-white transition-colors">AI Automation</a></li>
          <li><a href="ai-chatbots-voice.html" class="hover:text-white transition-colors">AI Chatbots &amp; Voice Agents</a></li>
        </ul>
      </div>

      <div>
        <h3 class="text-sm font-semibold text-white uppercase tracking-wider mb-4">Company</h3>
        <ul class="space-y-2.5 text-sm text-slate-400">
          <li><a href="about.html" class="hover:text-white transition-colors">About Zyntra</a></li>
          <li><a href="clients.html" class="hover:text-white transition-colors">How We Partner</a></li>
          <li><a href="insights.html" class="hover:text-white transition-colors">Insights</a></li>
          <li><a href="services.html" class="hover:text-white transition-colors">Services Directory</a></li>
          <li><a href="contact.html" class="hover:text-white transition-colors">Contact Us</a></li>
          <li><a href="privacy.html" class="hover:text-white transition-colors">Privacy Policy</a></li>
          <li><a href="terms.html" class="hover:text-white transition-colors">Terms &amp; Conditions</a></li>
        </ul>
      </div>

      <div>
        <h3 class="text-sm font-semibold text-white uppercase tracking-wider mb-4">Direct Contact</h3>
        <p class="text-sm text-slate-400 mb-4 leading-relaxed">
          Have a website, software, or marketing scope to discuss? Send us your requirements directly by email.
        </p>
        <div class="space-y-2.5">
          <a href="{MAILTO_GENERAL}" class="inline-flex items-center justify-center gap-2 w-full px-4 py-2.5 text-sm font-medium text-white bg-blue-600 hover:bg-blue-700 rounded-md transition-colors">
            {SVG_MAIL}
            <span>{EMAIL}</span>
          </a>
          <a href="contact.html#inquiry-form" class="inline-flex items-center justify-center w-full px-4 py-2.5 text-sm font-medium text-slate-200 bg-slate-900 hover:bg-slate-800 border border-slate-700 rounded-md transition-colors">
            Open Inquiry Form
          </a>
        </div>
      </div>
    </div>

    <div class="pt-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-500">
      <p>&copy; 2026 Zyntra. All rights reserved.</p>
      <div class="flex items-center gap-6">
        <a href="privacy.html" class="hover:text-slate-300 transition-colors">Privacy Policy</a>
        <a href="terms.html" class="hover:text-slate-300 transition-colors">Terms &amp; Conditions</a>
        <a href="{MAILTO_GENERAL}" class="hover:text-slate-300 transition-colors">{EMAIL}</a>
      </div>
    </div>
  </div>
</footer>"""


SHARED_SCRIPT = f"""<script>
document.addEventListener('DOMContentLoaded', function () {{
  var menuBtn = document.getElementById('mobile-menu-toggle');
  var drawer = document.getElementById('mobile-nav-drawer');
  if (menuBtn && drawer) {{
    menuBtn.addEventListener('click', function () {{
      var hidden = drawer.classList.toggle('hidden');
      menuBtn.setAttribute('aria-expanded', String(!hidden));
      menuBtn.setAttribute('aria-label', hidden ? 'Open navigation' : 'Close navigation');
    }});
  }}

  var srvToggle = document.getElementById('mobile-services-toggle');
  var srvList = document.getElementById('mobile-services-list');
  if (srvToggle && srvList) {{
    srvToggle.addEventListener('click', function () {{
      var hidden = srvList.classList.toggle('hidden');
      srvToggle.setAttribute('aria-expanded', String(!hidden));
    }});
  }}

  document.querySelectorAll('[data-faq-btn]').forEach(function (btn) {{
    btn.addEventListener('click', function () {{
      var panelId = btn.getAttribute('aria-controls');
      var panel = document.getElementById(panelId);
      if (!panel) return;
      var expanded = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!expanded));
      panel.classList.toggle('hidden', expanded);
    }});
  }});

  document.querySelectorAll('form[data-email-form]').forEach(function (form) {{
    form.addEventListener('submit', function (e) {{
      e.preventDefault();
      var formData = new FormData(form);
      var name = (formData.get('name') || '').toString().trim();
      var company = (formData.get('company') || '').toString().trim();
      var email = (formData.get('email') || '').toString().trim();
      var phone = (formData.get('phone') || '').toString().trim();
      var service = (formData.get('service') || '').toString().trim();
      var details = (formData.get('details') || '').toString().trim();

      var subject = 'Zyntra Inquiry' + (service ? ': ' + service : '') + (company ? ' (' + company + ')' : '');
      var bodyLines = [
        'Name: ' + name,
        'Company: ' + (company || 'Not provided'),
        'Reply Email: ' + email,
        'Phone: ' + (phone || 'Not provided'),
        'Service Needed: ' + (service || 'General Inquiry'),
        '',
        'Project Details:',
        details
      ];
      var bodyText = bodyLines.join('\\n');
      var mailtoHref = 'mailto:{EMAIL}?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(bodyText);

      var outBox = form.parentElement.querySelector('[data-form-output]');
      if (outBox) {{
        var mailLink = outBox.querySelector('[data-mailto-link]');
        var copyBtn = outBox.querySelector('[data-copy-btn]');
        var preview = outBox.querySelector('[data-preview-text]');
        if (mailLink) mailLink.href = mailtoHref;
        if (preview) preview.textContent = bodyText;
        if (copyBtn) {{
          copyBtn.onclick = function () {{
            if (navigator.clipboard && navigator.clipboard.writeText) {{
              navigator.clipboard.writeText('To: {EMAIL}\\nSubject: ' + subject + '\\n\\n' + bodyText).then(function () {{
                copyBtn.textContent = 'Copied to Clipboard';
                setTimeout(function () {{ copyBtn.textContent = 'Copy Inquiry Text'; }}, 2500);
              }});
            }}
          }};
        }}
        outBox.classList.remove('hidden');
      }}

      window.location.href = mailtoHref;
    }});
  }});
}});
</script>"""


def wrap_page(title, description, slug, active_id, main_html, page_schema=None):
    main_html = inject_page_art(main_html, slug)
    return f"""{head_block(title, description, slug, page_schema)}
<body class="site-page bg-white text-slate-800 antialiased min-h-screen flex flex-col">
{header_block(active_id)}
<main class="flex-1">
{main_html}
</main>
{footer_block()}
{SHARED_SCRIPT}
</body>
</html>
"""


def inquiry_form_block(form_id="inquiry-form", heading="Send Project Details", subtext=f"Complete this form to draft a structured email directly to {EMAIL}."):
    return f"""<div id="{esc(form_id)}" class="bg-[#111827] border border-slate-800 rounded-lg p-6 sm:p-8">
  <h2 class="text-xl font-semibold text-white">{esc(heading)}</h2>
  <p class="text-sm text-slate-400 mt-1 mb-6">{esc(subtext)}</p>

  <form data-email-form class="space-y-4">
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
      <div>
        <label class="block text-xs font-medium text-slate-300 uppercase tracking-wider mb-1.5" for="{esc(form_id)}-name">Full Name *</label>
        <input id="{esc(form_id)}-name" name="name" type="text" required placeholder="Your name" class="w-full px-3.5 py-2.5 bg-[#0B0F17] border border-slate-700 rounded-md text-sm text-white placeholder-slate-500 focus:outline-none focus:border-blue-500">
      </div>
      <div>
        <label class="block text-xs font-medium text-slate-300 uppercase tracking-wider mb-1.5" for="{esc(form_id)}-company">Company / Website</label>
        <input id="{esc(form_id)}-company" name="company" type="text" placeholder="Company name or URL" class="w-full px-3.5 py-2.5 bg-[#0B0F17] border border-slate-700 rounded-md text-sm text-white placeholder-slate-500 focus:outline-none focus:border-blue-500">
      </div>
    </div>

    <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
      <div>
        <label class="block text-xs font-medium text-slate-300 uppercase tracking-wider mb-1.5" for="{esc(form_id)}-email">Email Address *</label>
        <input id="{esc(form_id)}-email" name="email" type="email" required placeholder="you@company.com" class="w-full px-3.5 py-2.5 bg-[#0B0F17] border border-slate-700 rounded-md text-sm text-white placeholder-slate-500 focus:outline-none focus:border-blue-500">
      </div>
      <div>
        <label class="block text-xs font-medium text-slate-300 uppercase tracking-wider mb-1.5" for="{esc(form_id)}-phone">Phone Number (Optional)</label>
        <input id="{esc(form_id)}-phone" name="phone" type="tel" placeholder="+1 555 010 0000" class="w-full px-3.5 py-2.5 bg-[#0B0F17] border border-slate-700 rounded-md text-sm text-white placeholder-slate-500 focus:outline-none focus:border-blue-500">
      </div>
    </div>

    <div>
      <label class="block text-xs font-medium text-slate-300 uppercase tracking-wider mb-1.5" for="{esc(form_id)}-service">Service Needed *</label>
      <select id="{esc(form_id)}-service" name="service" required class="w-full px-3.5 py-2.5 bg-[#0B0F17] border border-slate-700 rounded-md text-sm text-white focus:outline-none focus:border-blue-500">
        <option value="" disabled selected>Select a service</option>
        <option value="Website Development">Website Development</option>
        <option value="Application Development">Application Development</option>
        <option value="Technical & On-Page SEO">Technical &amp; On-Page SEO</option>
        <option value="GEO / AEO Search Structuring">GEO / AEO Search Structuring</option>
        <option value="Social Media Marketing">Social Media Marketing</option>
        <option value="Meta Ads Management">Meta Ads Management</option>
        <option value="Google Ads Management">Google Ads Management</option>
        <option value="AI Automation">AI Automation</option>
        <option value="AI Chatbots & Voice Agents">AI Chatbots &amp; Voice Agents</option>
        <option value="Multiple Services">Multiple Services</option>
      </select>
    </div>

    <div>
      <label class="block text-xs font-medium text-slate-300 uppercase tracking-wider mb-1.5" for="{esc(form_id)}-details">Project Scope &amp; Goals *</label>
      <textarea id="{esc(form_id)}-details" name="details" rows="4" required placeholder="Briefly describe what you are building, your timeline, and any existing URLs." class="w-full px-3.5 py-2.5 bg-[#0B0F17] border border-slate-700 rounded-md text-sm text-white placeholder-slate-500 focus:outline-none focus:border-blue-500"></textarea>
    </div>

    <div class="pt-1 flex flex-col sm:flex-row sm:items-center gap-3">
      <button type="submit" class="inline-flex items-center justify-center gap-2 px-5 py-3 text-sm font-semibold text-white bg-blue-600 hover:bg-blue-700 rounded-md transition-colors cursor-pointer">
        {SVG_MAIL}
        <span>Prepare &amp; Send Email</span>
      </button>
      <span class="text-xs text-slate-400">Opens your email client addressed to {EMAIL}.</span>
    </div>
  </form>

  <div data-form-output class="hidden mt-6 p-4 bg-[#0B0F17] border border-sky-500/40 rounded-md space-y-3">
    <div class="text-sm font-semibold text-white">Email Draft Ready for {EMAIL}</div>
    <p class="text-xs text-slate-400">If your email app did not open automatically, use either option below to send your message:</p>
    <pre data-preview-text class="text-xs font-mono text-slate-300 bg-slate-900 p-3 rounded border border-slate-800 whitespace-pre-wrap"></pre>
    <div class="flex flex-wrap gap-2.5">
      <a data-mailto-link href="{MAILTO_GENERAL}" class="inline-flex items-center gap-1.5 px-3.5 py-2 text-xs font-semibold text-white bg-blue-600 hover:bg-blue-700 rounded-md">Open in Email Client</a>
      <button type="button" data-copy-btn class="inline-flex items-center gap-1.5 px-3.5 py-2 text-xs font-medium text-slate-200 bg-slate-800 hover:bg-slate-700 border border-slate-700 rounded-md cursor-pointer">Copy Inquiry Text</button>
    </div>
  </div>
</div>"""


def build_home():
    cards_html = "\n".join(
      f'''      <a href="{s['slug']}" class="home-service-card block p-6 bg-[#111827] border border-slate-800 hover:border-slate-600 rounded-lg transition-colors">
        {art_markup(SERVICE_ART[s['slug']], "service-card-art")}
        <div class="text-xs font-mono uppercase tracking-wider text-sky-400 mb-2">{esc(s['category'])}</div>
        <h3 class="text-lg font-semibold text-white mb-2">{esc(s['name'])}</h3>
        <p class="text-sm text-slate-400 leading-relaxed mb-4">{esc(s['short_desc'])}</p>
        <span class="inline-flex items-center gap-1.5 text-sm font-medium text-blue-400">
          <span>Service details</span>
          {SVG_ARROW}
        </span>
      </a>'''
        for s in SERVICE_PAGES
    )

    main = f"""<section class="home-hero">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 sm:py-28">
    <div class="home-hero-grid">
      <div class="home-hero-copy space-y-6">
        <p class="eyebrow">Web development, search, and social media</p>
        <h1>Websites, search visibility, and social content for businesses.</h1>
        <p class="text-base sm:text-lg leading-relaxed max-w-2xl">Zyntra provides website and application development, SEO, social media marketing, paid Meta and Google campaigns, and workflow automation.</p>
        <div class="flex flex-wrap items-center gap-3 pt-2">
          <a href="contact.html#inquiry-form" class="button button-primary">Discuss your project</a>
          <a href="services.html" class="button button-secondary">Explore our services</a>
        </div>
      </div>
      <aside class="hero-service-index" aria-label="Service areas">
        <img class="hero-service-illustration" src="assets/images/hero-service-stilllife.jpg" alt="A sculptural cobalt path connects a laptop, search lens, and megaphone" width="1536" height="1024" decoding="async" fetchpriority="high">
        <p class="eyebrow">Services at a glance</p>
        <ul>
          <li><a href="web-development.html"><span>Build</span><strong>Websites and applications</strong></a></li>
          <li><a href="seo-services.html"><span>Get found</span><strong>SEO, GEO, and AEO</strong></a></li>
          <li><a href="digital-marketing.html"><span>Engage</span><strong>Social media marketing</strong></a></li>
          <li><a href="meta-ads.html"><span>Acquire</span><strong>Meta and Google Ads</strong></a></li>
          <li><a href="ai-solutions.html"><span>Automate</span><strong>Workflows and support assistants</strong></a></li>
        </ul>
        <a class="hero-service-all" href="services.html">View all services</a>
      </div>
    </div>
  </div>
</section>

<section class="border-b border-slate-800 bg-[#0F1623]/50">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 sm:py-20">
    <div class="max-w-2xl mb-10">
      <div class="eyebrow mb-2">Services</div>
      <h2 class="text-2xl sm:text-3xl font-bold tracking-tight">Services for the work ahead</h2>
      <p class="text-sm sm:text-base text-slate-400 mt-2">
        Select an individual service or combine engineering, search visibility, and paid acquisition into one coherent roadmap.
      </p>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
{cards_html}
    </div>
  </div>
</section>

<section class="border-b border-slate-800 bg-[#0B0F17]">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 sm:py-20">
    <div class="max-w-2xl mb-10">
      <div class="text-xs font-mono uppercase tracking-wider text-sky-400 mb-2">Workflow</div>
      <h2 class="text-2xl sm:text-3xl font-bold text-white tracking-tight">How Every Project Runs</h2>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-4 gap-5">
      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg">
        <div class="text-xs font-mono text-sky-400 mb-2">01 / AUDIT</div>
        <h3 class="text-base font-semibold text-white mb-2">Technical &amp; Funnel Review</h3>
        <p class="text-sm text-slate-400 leading-relaxed">We inspect your existing site, analytics tracking, search setup, or project brief to spot real bottlenecks.</p>
      </div>
      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg">
        <div class="text-xs font-mono text-sky-400 mb-2">02 / SCOPE</div>
        <h3 class="text-base font-semibold text-white mb-2">Clear Architecture</h3>
        <p class="text-sm text-slate-400 leading-relaxed">You receive a concrete sitemap, campaign structure, deliverables list, and timeline before work begins.</p>
      </div>
      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg">
        <div class="text-xs font-mono text-sky-400 mb-2">03 / BUILD</div>
        <h3 class="text-base font-semibold text-white mb-2">Implementation &amp; QA</h3>
        <p class="text-sm text-slate-400 leading-relaxed">We build pages, configure tracking, test forms across devices, and validate DNS, favicon, and legal pages.</p>
      </div>
      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg">
        <div class="text-xs font-mono text-sky-400 mb-2">04 / REVIEW</div>
        <h3 class="text-base font-semibold text-white mb-2">Ongoing Reporting</h3>
        <p class="text-sm text-slate-400 leading-relaxed">After launch, we track actual search impressions, page health, and inquiry volume without inflated vanity numbers.</p>
      </div>
    </div>
  </div>
</section>

<section id="home-inquiry" class="bg-[#0F1623]/40 py-16 sm:py-20">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-10 items-start">
      <div class="lg:col-span-5 space-y-5">
        <div class="text-xs font-mono uppercase tracking-wider text-sky-400">Get in Touch</div>
        <h2 class="text-2xl sm:text-3xl font-bold text-white tracking-tight">Discuss Your Website or Marketing Project</h2>
        <p class="text-sm sm:text-base text-slate-400 leading-relaxed">
          Tell us what you are looking to build, fix, or promote. We review every inquiry personally and respond by email within one business day.
        </p>
        <div class="p-5 bg-[#111827] border border-slate-800 rounded-lg space-y-3">
          <div class="text-xs font-mono uppercase tracking-wider text-slate-400">Direct Email</div>
          <a href="{MAILTO_GENERAL}" class="inline-flex items-center gap-2 text-base font-semibold text-sky-400 hover:text-sky-300">
            {SVG_MAIL}
            <span>{EMAIL}</span>
          </a>
          <p class="text-xs text-slate-400">All project inquiries, technical audits, and legal notices are handled directly via email.</p>
        </div>
      </div>
      <div class="lg:col-span-7">
        {inquiry_form_block("home-form", "Project Inquiry Form", f"Submitting opens an email draft addressed to {EMAIL} and shows a copyable summary.")}
      </div>
    </div>
  </div>
</section>"""

    return wrap_page(
        "Web Development, SEO & Social Media Marketing | Zyntra",
        "Zyntra provides website and application development, SEO, social media marketing, paid advertising, and workflow automation.",
        "index.html",
        "home",
        main,
    )


def build_services_hub():
    cards = "\n".join(
        f'''      <div class="service-directory-card p-6 bg-[#111827] border border-slate-800 rounded-lg flex flex-col justify-between">
        <div>
          {art_markup(SERVICE_ART[s['slug']], "service-card-art")}
          <div class="text-xs font-mono uppercase tracking-wider text-sky-400 mb-2">{esc(s['category'])}</div>
          <h2 class="text-xl font-semibold text-white mb-2">{esc(s['name'])}</h2>
          <p class="text-sm text-slate-400 leading-relaxed mb-4">{esc(s['intro'])}</p>
          <ul class="space-y-2 mb-6">
            {"".join(f'<li class="flex items-start gap-2 text-xs text-slate-300">{SVG_CHECK}<span>{esc(d[0])}</span></li>' for d in s['deliverables'][:3])}
          </ul>
        </div>
        <a href="{s['slug']}" class="inline-flex items-center gap-1.5 text-sm font-medium text-blue-400 hover:text-blue-300">
          <span>Read full scope</span>
          {SVG_ARROW}
        </a>
      </div>'''
        for s in SERVICE_PAGES
    )

    main = f"""<section class="border-b border-slate-800 py-16">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="max-w-3xl space-y-4">
      <div class="text-xs font-mono uppercase tracking-wider text-sky-400">Services Directory</div>
      <h1 class="text-3xl sm:text-4xl font-bold text-white tracking-tight">Services &amp; Technical Capabilities</h1>
      <p class="text-base text-slate-300 leading-relaxed">
        Every engagement at Zyntra is scoped around concrete deliverables: clean code, verifiable analytics tracking, and direct communication.
      </p>
    </div>
  </div>
</section>

<section class="py-16">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
{cards}
  </div>
</section>"""

    return wrap_page(
        "Web, Search & Social Media Services | Zyntra",
        "Explore Zyntra services for website development, applications, SEO, social media marketing, paid advertising, and workflow automation.",
        "services.html",
        "services",
        main,
    )


def build_service_detail(s):
    deliv_html = "\n".join(
        f'''      <div class="p-5 bg-[#111827] border border-slate-800 rounded-lg">
        <div class="flex items-start gap-2.5">
          {SVG_CHECK}
          <div>
            <h3 class="text-base font-semibold text-white">{esc(title)}</h3>
            <p class="text-sm text-slate-400 mt-1 leading-relaxed">{esc(desc)}</p>
          </div>
        </div>
      </div>'''
        for title, desc in s["deliverables"]
    )

    proc_html = "\n".join(
        f'''      <div class="p-5 bg-[#111827] border border-slate-800 rounded-lg">
        <h3 class="text-sm font-semibold text-white mb-1.5">{esc(step)}</h3>
        <p class="text-sm text-slate-400 leading-relaxed">{esc(desc)}</p>
      </div>'''
        for step, desc in s["process"]
    )

    spec_rows = "\n".join(
        f'''          <tr class="border-t border-slate-800">
            <th class="py-3 pr-4 text-left text-xs font-mono uppercase text-slate-400 w-36 align-top">{esc(k)}</th>
            <td class="py-3 text-sm text-slate-200">{esc(v)}</td>
          </tr>'''
        for k, v in s["specs"]
    )

    faq_items = "\n".join(
        f'''      <div class="border border-slate-800 rounded-lg bg-[#111827]">
        <button type="button" data-faq-btn aria-expanded="false" aria-controls="faq-{idx}" class="w-full px-5 py-4 text-left flex items-center justify-between gap-4 font-medium text-sm sm:text-base text-white">
          <span>{esc(q)}</span>
          {SVG_CHEVRON}
        </button>
        <div id="faq-{idx}" class="hidden px-5 pb-4 text-sm text-slate-400 leading-relaxed border-t border-slate-800/80 pt-3">
          {esc(a)}
        </div>
      </div>'''
        for idx, (q, a) in enumerate(s["faqs"])
    )

    main = f"""<section class="border-b border-slate-800 py-16">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-10 items-start">
      <div class="lg:col-span-7 space-y-5">
        <div class="text-xs font-mono uppercase tracking-wider text-sky-400">{esc(s['category'])} / {esc(s['name'])}</div>
        <h1 class="text-3xl sm:text-4xl font-bold text-white tracking-tight leading-tight">{esc(s['headline'])}</h1>
        <p class="text-base text-slate-300 leading-relaxed">{esc(s['intro'])}</p>
        <div class="flex flex-wrap gap-3 pt-2">
          <a href="#service-inquiry" class="inline-flex items-center gap-2 px-5 py-2.5 text-sm font-semibold text-white bg-blue-600 hover:bg-blue-700 rounded-md transition-colors">
            <span>Request Scope</span>
            {SVG_ARROW}
          </a>
          <a href="{MAILTO_GENERAL}" class="inline-flex items-center gap-2 px-4 py-2.5 text-sm font-medium text-slate-200 bg-slate-900 hover:bg-slate-800 border border-slate-700 rounded-md transition-colors">
            {SVG_MAIL}
            <span>{EMAIL}</span>
          </a>
        </div>
      </div>

      <div class="lg:col-span-5 bg-[#111827] border border-slate-800 rounded-lg p-6">
        {art_markup(SERVICE_ART[s['slug']], "service-detail-art")}
        <div class="text-xs font-mono uppercase tracking-wider text-slate-400 mb-3">Service Specifications</div>
        <table class="w-full">
          <tbody>
{spec_rows}
          </tbody>
        </table>
      </div>
    </div>
  </div>
</section>

<section class="border-b border-slate-800 py-16 bg-[#0F1623]/40">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <h2 class="text-2xl font-bold text-white mb-6">{esc(s['deliverables_title'])}</h2>
    <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
{deliv_html}
    </div>
  </div>
</section>

<section class="border-b border-slate-800 py-16">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <h2 class="text-2xl font-bold text-white mb-6">Execution Steps</h2>
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
{proc_html}
    </div>
  </div>
</section>

<section class="border-b border-slate-800 py-16 bg-[#0F1623]/40">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
    <h2 class="text-2xl font-bold text-white mb-6">Common Questions</h2>
    <div class="space-y-3">
{faq_items}
    </div>
  </div>
</section>

<section id="service-inquiry" class="py-16">
  <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
    {inquiry_form_block("service-form", f"Inquire About {s['name']}", f"Send your project details directly to {EMAIL}.")}
  </div>
</section>"""

    domain = configured_domain()
    provider = {"@id": f"{domain}/#organization"} if domain else {"@type": "Organization", "name": "Zyntra"}
    service_schema = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": s["name"],
        "serviceType": s["name"],
        "description": s["description"],
        "provider": provider,
    }
    return wrap_page(s["title"], s["description"], s["slug"], s["nav_id"], main, service_schema)


def build_insights():
    main = """<section class="border-b border-slate-800 py-16">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-5">
    <p class="eyebrow">Insights</p>
    <h1 class="text-3xl sm:text-4xl font-bold tracking-tight">Practical notes for digital projects</h1>
    <p class="text-base sm:text-lg leading-relaxed">Guidance on planning websites, improving search foundations, and choosing automation where it fits.</p>
  </div>
</section>
<section class="py-16">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 divide-y divide-slate-200">
    <article class="py-8 first:pt-0">
      <p class="eyebrow mb-2">Website planning</p>
      <h2 class="text-2xl font-semibold mb-3">Start a website rebuild with the content and decisions</h2>
      <p class="leading-relaxed mb-4">Before choosing a layout, list the audiences, services, and actions the site must support. Confirm the page inventory, who owns the copy and imagery, which forms are needed, and where each form should send its information.</p>
      <p class="leading-relaxed">This makes the sitemap, content gaps, and technical requirements visible early. It also helps prevent a polished design from hiding unresolved questions about the offer or how leads will be handled.</p>
    </article>
    <article class="py-8">
      <p class="eyebrow mb-2">Search foundations</p>
      <h2 class="text-2xl font-semibold mb-3">Check crawlability before expanding SEO content</h2>
      <p class="leading-relaxed mb-4">Review whether important pages can be reached through ordinary links, return the intended status, and have distinct titles and descriptions. Check canonical URLs, sitemap entries, and mobile rendering before adding more pages.</p>
      <p class="leading-relaxed">Use Search Console and a crawl of the actual site to identify issues. Ranking outcomes depend on external search systems, so report observed indexing and query data rather than promising positions.</p>
    </article>
    <article class="py-8">
      <p class="eyebrow mb-2">Workflow automation</p>
      <h2 class="text-2xl font-semibold mb-3">Map a workflow before adding an AI assistant</h2>
      <p class="leading-relaxed mb-4">Write down the trigger, input, decision rules, destination, and exception path for a repeated task. If those rules are stable, a standard form, integration, or conditional workflow may be sufficient.</p>
      <p class="leading-relaxed">For an assistant, define approved information, boundaries, and a human handoff before connecting it to customer-facing channels. Keep access to customer records out of scope unless separately reviewed and authorized.</p>
    </article>
  </div>
</section>
<section class="border-t border-slate-200 bg-[#0F1623]/40 py-12">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row sm:items-center justify-between gap-5">
    <div><h2 class="text-xl font-semibold">Have a project in mind?</h2><p class="mt-1">Share the scope and the decisions you are working through.</p></div>
    <a href="contact.html#inquiry-form" class="button button-primary">Discuss your project</a>
  </div>
</section>"""
    return wrap_page(
        "Digital Services Insights | Zyntra",
        "Practical notes on website planning, search foundations, and workflow automation.",
        "insights.html",
        "insights",
        main,
    )


def build_about():
    main = f"""<section class="border-b border-slate-800 py-16">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-5">
    <div class="text-xs font-mono uppercase tracking-wider text-sky-400">About Zyntra</div>
    <h1 class="text-3xl sm:text-4xl font-bold text-white tracking-tight">Straightforward Web Engineering and Search Marketing</h1>
    <p class="text-base sm:text-lg text-slate-300 leading-relaxed">
      Zyntra works across website and application development, search visibility, paid advertising, and workflow automation. The work is scoped around clear deliverables, direct communication, and access to the accounts and code used to deliver it.
    </p>
  </div>
</section>

<section class="border-b border-slate-800 py-16 bg-[#0F1623]/40">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <h2 class="text-2xl font-bold text-white mb-8">How We Operate</h2>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg space-y-2">
        <h3 class="text-base font-semibold text-white">No Artificial Metrics</h3>
        <p class="text-sm text-slate-400 leading-relaxed">We report directly from your own Google Search Console, Analytics, and ad accounts. We do not publish synthetic performance claims.</p>
      </div>
      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg space-y-2">
        <h3 class="text-base font-semibold text-white">Clean, Maintainable Code</h3>
        <p class="text-sm text-slate-400 leading-relaxed">Every website is built with accessible HTML, responsive layouts, proper favicons, legal pages, and fast load times without heavy clutter.</p>
      </div>
      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg space-y-2">
        <h3 class="text-base font-semibold text-white">Full Client Ownership</h3>
        <p class="text-sm text-slate-400 leading-relaxed">You retain ownership of your custom domain, source code repository, hosting setup, and advertising accounts at every stage.</p>
      </div>
    </div>
  </div>
</section>

<section class="py-16">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-6 p-6 sm:p-8 bg-[#111827] border border-slate-800 rounded-lg">
    <div>
      <h2 class="text-xl font-semibold text-white">Ready to Review Your Project?</h2>
      <p class="text-sm text-slate-400 mt-1">Send your current site URL or project goals to {EMAIL}.</p>
    </div>
    <a href="contact.html" class="inline-flex items-center gap-2 px-5 py-2.5 text-sm font-semibold text-white bg-blue-600 hover:bg-blue-700 rounded-md shrink-0 transition-colors">
      <span>Contact Us</span>
      {SVG_ARROW}
    </a>
  </div>
</section>"""

    return wrap_page(
        "About Zyntra | Web Development and Social Media",
        "Learn how Zyntra approaches website development, technical SEO, paid search management, and transparent client ownership.",
        "about.html",
        "about",
        main,
    )


def build_clients():
    main = f"""<section class="border-b border-slate-800 py-16">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-5">
    <div class="text-xs font-mono uppercase tracking-wider text-sky-400">Client Partnerships</div>
    <h1 class="text-3xl sm:text-4xl font-bold text-white tracking-tight">How We Partner With Businesses</h1>
    <p class="text-base sm:text-lg text-slate-300 leading-relaxed">
      Project work begins with a written scope, agreed deliverables, and access to the accounts and materials needed to do the work. Reporting uses the client’s own platform data.
    </p>
  </div>
</section>

<section class="border-b border-slate-800 py-16 bg-[#0F1623]/40">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <h2 class="text-2xl font-bold text-white mb-6">Industries &amp; Business Types</h2>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg space-y-2">
        <h3 class="text-base font-semibold text-white">B2B &amp; Professional Services</h3>
        <p class="text-sm text-slate-400 leading-relaxed">Consultancies, legal practices, accounting firms, and regional service providers needing clear credibility and direct lead routing.</p>
      </div>
      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg space-y-2">
        <h3 class="text-base font-semibold text-white">Software &amp; SaaS Teams</h3>
        <p class="text-sm text-slate-400 leading-relaxed">Product teams needing documentation-ready marketing websites, customer portals, technical SEO, and structured search visibility.</p>
      </div>
      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg space-y-2">
        <h3 class="text-base font-semibold text-white">E-Commerce &amp; D2C Brands</h3>
        <p class="text-sm text-slate-400 leading-relaxed">Consumer brands focused on faster storefront landing pages, clean Meta/Google Ads attribution, and automated support routing.</p>
      </div>
    </div>
  </div>
</section>

<section class="border-b border-slate-800 py-16">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <h2 class="text-2xl font-bold text-white mb-6">Standard Pre-Launch Checklist</h2>
    <p class="text-sm text-slate-400 mb-6 max-w-2xl">
      Every website we build goes through a mandatory verification pass before connecting your custom domain and going live:
    </p>
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 max-w-4xl">
      <div class="p-4 bg-[#111827] border border-slate-800 rounded-lg flex items-start gap-2.5 text-sm text-slate-300">
        {SVG_CHECK}<span>Custom domain DNS and HTTPS SSL certificates verified</span>
      </div>
      <div class="p-4 bg-[#111827] border border-slate-800 rounded-lg flex items-start gap-2.5 text-sm text-slate-300">
        {SVG_CHECK}<span>Browser favicon and mobile touch icons installed</span>
      </div>
      <div class="p-4 bg-[#111827] border border-slate-800 rounded-lg flex items-start gap-2.5 text-sm text-slate-300">
        {SVG_CHECK}<span>Privacy Policy and Terms &amp; Conditions pages published</span>
      </div>
      <div class="p-4 bg-[#111827] border border-slate-800 rounded-lg flex items-start gap-2.5 text-sm text-slate-300">
        {SVG_CHECK}<span>Contact email and inquiry forms tested end-to-end</span>
      </div>
    </div>
  </div>
</section>

<section class="py-16">
  <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
    {inquiry_form_block("partner-form", "Start a Conversation", f"Share your current website or campaign needs. Direct contact: {EMAIL}.")}
  </div>
</section>"""

    return wrap_page(
        "How We Partner | Zyntra",
        "Overview of industries served, project checklists, and how Zyntra structures client engagements.",
        "clients.html",
        "clients",
        main,
    )


def build_contact():
    main = f"""<section class="border-b border-slate-800 py-16">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="max-w-2xl space-y-4">
      <div class="text-xs font-mono uppercase tracking-wider text-sky-400">Contact</div>
      <h1 class="text-3xl sm:text-4xl font-bold text-white tracking-tight">Contact Zyntra</h1>
      <p class="text-base text-slate-300 leading-relaxed">
        Reach out directly by email or use the form below to send a structured project brief. We respond to all inquiries within one business day.
      </p>
    </div>
  </div>
</section>

<section class="py-16">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-10 items-start">
    <div class="lg:col-span-4 space-y-5">
      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg space-y-3">
        <div class="text-xs font-mono uppercase tracking-wider text-slate-400">Primary Email</div>
        <a href="{MAILTO_GENERAL}" class="inline-flex items-center gap-2 text-base font-semibold text-sky-400 hover:text-sky-300 break-all">
          {SVG_MAIL}
          <span>{EMAIL}</span>
        </a>
        <p class="text-sm text-slate-400 leading-relaxed">
          All consultations, website scoping, advertising audits, and support inquiries are managed at this address.
        </p>
      </div>

      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg space-y-3">
        <div class="text-xs font-mono uppercase tracking-wider text-slate-400">Response Hours</div>
        <p class="text-sm text-slate-200 font-medium">Monday to Saturday, 10:00 AM to 7:00 PM IST</p>
        <p class="text-xs text-slate-400">Remote collaboration across India, UAE, UK, Europe, and North America.</p>
      </div>

      <div class="p-6 bg-[#111827] border border-slate-800 rounded-lg space-y-2">
        <div class="text-xs font-mono uppercase tracking-wider text-slate-400">What to Include</div>
        <ul class="space-y-2 text-sm text-slate-400 pt-1">
          <li class="flex items-start gap-2">{SVG_CHECK}<span>Your current website URL (if applicable)</span></li>
          <li class="flex items-start gap-2">{SVG_CHECK}<span>Core goal (new site, SEO fixes, or ads)</span></li>
          <li class="flex items-start gap-2">{SVG_CHECK}<span>Preferred timeline</span></li>
        </ul>
      </div>
    </div>

    <div class="lg:col-span-8">
      {inquiry_form_block("inquiry-form", "Project Inquiry Form", f"Submitting prepares a direct email to {EMAIL}.")}
    </div>
  </div>
</section>"""

    return wrap_page(
        "Contact Zyntra | Project Inquiries",
        f"Contact Zyntra directly at {EMAIL} or submit a project inquiry form.",
        "contact.html",
        "contact",
        main,
    )


def build_privacy():
    main = f"""<section class="border-b border-slate-800 py-14">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-3">
    <div class="text-xs font-mono uppercase tracking-wider text-sky-400">Legal</div>
    <h1 class="text-3xl sm:text-4xl font-bold text-white tracking-tight">Privacy Policy</h1>
    <p class="text-sm text-slate-400">Last updated: December 3, 2026</p>
  </div>
</section>

<section class="py-14">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-8 text-sm sm:text-base text-slate-300 leading-relaxed">
    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">1. Overview</h2>
      <p>Zyntra respects your privacy. This Privacy Policy explains what information may be shared when you visit our website or contact us by email at <a href="{MAILTO_GENERAL}" class="text-sky-400 underline">{EMAIL}</a>.</p>
    </div>

    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">2. Information You Provide</h2>
      <p>When you submit an inquiry or email us directly, we receive only the details you choose to send, such as your name, company name, email address, optional phone number, and project description. Forms on this static website draft an email through your device's email client and do not store submissions in hidden background databases.</p>
    </div>

    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">3. How We Use Information</h2>
      <p>Information sent to us is used strictly to respond to your inquiry, scope requested services, prepare project proposals, and communicate regarding active work. We do not sell, rent, or trade contact details to third parties.</p>
    </div>

    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">4. Cookies and Server Logs</h2>
      <p>Standard hosting infrastructure may temporarily record basic request metadata (such as IP address, browser user agent, and requested path) for security and uptime maintenance. We do not embed invasive ad-retargeting pixels or sell browsing profiles.</p>
    </div>

    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">5. Data Retention and Deletion</h2>
      <p>We retain email correspondence only as long as necessary for active client communication or legal recordkeeping. You may request access to, correction of, or deletion of your inquiry correspondence at any time by writing to <a href="{MAILTO_GENERAL}" class="text-sky-400 underline">{EMAIL}</a>.</p>
    </div>

    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">6. Contact</h2>
      <p>For privacy questions or deletion requests, email <a href="{MAILTO_GENERAL}" class="text-sky-400 underline">{EMAIL}</a>.</p>
    </div>
  </div>
</section>"""

    return wrap_page(
        "Privacy Policy | Zyntra",
        "Privacy Policy for Zyntra covering inquiry data, email communications, and user rights.",
        "privacy.html",
        "privacy",
        main,
    )


def build_terms():
    main = f"""<section class="border-b border-slate-800 py-14">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-3">
    <div class="text-xs font-mono uppercase tracking-wider text-sky-400">Legal</div>
    <h1 class="text-3xl sm:text-4xl font-bold text-white tracking-tight">Terms and Conditions</h1>
    <p class="text-sm text-slate-400">Last updated: December 3, 2026</p>
  </div>
</section>

<section class="py-14">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-8 text-sm sm:text-base text-slate-300 leading-relaxed">
    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">1. Acceptance of Terms</h2>
      <p>By accessing this website, you agree to these Terms and Conditions. If you do not agree with any part of these terms, please discontinue use of the site.</p>
    </div>

    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">2. Scope of Services</h2>
      <p>Information on this website describes general capabilities offered by Zyntra. Specific project deliverables, pricing, timelines, and payment schedules are governed strictly by written agreements confirmed with each client prior to work starting.</p>
    </div>

    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">3. Intellectual Property</h2>
      <p>Site design, text, and brand assets on this website belong to Zyntra unless otherwise noted. Upon full payment under a client agreement, ownership of custom client deliverables transfers as specified in that project scope.</p>
    </div>

    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">4. Third-Party Platforms</h2>
      <p>Services involving third-party platforms (such as Google Search, Google Ads, Meta Ads, DNS registrars, or cloud hosting providers) remain subject to each platform's own policies, billing terms, and availability. Zyntra does not guarantee specific search engine rankings or advertising outcomes controlled by third-party algorithms.</p>
    </div>

    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">5. Limitation of Liability</h2>
      <p>This website is provided on an "as is" basis for informational purposes. To the fullest extent permitted by law, Zyntra shall not be liable for indirect or consequential damages arising from website downtime or external link usage.</p>
    </div>

    <div class="space-y-2">
      <h2 class="text-lg font-semibold text-white">6. Contact</h2>
      <p>Questions regarding these Terms and Conditions can be sent to <a href="{MAILTO_GENERAL}" class="text-sky-400 underline">{EMAIL}</a>.</p>
    </div>
  </div>
</section>"""

    return wrap_page(
        "Terms and Conditions | Zyntra",
        "Terms and Conditions governing use of the Zyntra website and services.",
        "terms.html",
        "terms",
        main,
    )


def build_404():
    main = """<section class="py-24">
  <div class="max-w-xl mx-auto px-4 sm:px-6 text-center space-y-5">
    <div class="text-xs font-mono uppercase tracking-wider text-sky-400">404 Error</div>
    <h1 class="text-3xl sm:text-4xl font-bold text-white">Page Not Found</h1>
    <p class="text-sm sm:text-base text-slate-400">The requested page does not exist or may have moved.</p>
    <div class="pt-2 flex items-center justify-center gap-3">
      <a href="index.html" class="px-5 py-2.5 text-sm font-semibold text-white bg-blue-600 hover:bg-blue-700 rounded-md transition-colors">Back to Home</a>
      <a href="contact.html" class="px-5 py-2.5 text-sm font-medium text-slate-200 bg-slate-900 hover:bg-slate-800 border border-slate-700 rounded-md transition-colors">Contact Us</a>
    </div>
  </div>
</section>"""

    return wrap_page(
        "Page Not Found | Zyntra",
        "The requested page could not be found on Zyntra.",
        "404.html",
        "404",
        main,
    )


def write_outputs(pages):
    os.makedirs(PUBLIC_DIR, exist_ok=True)

    # Remove old Stitch screenshots folder if present
    screenshots_dir = os.path.join(BASE_DIR, "assets", "screenshots")
    if os.path.exists(screenshots_dir):
        shutil.rmtree(screenshots_dir)

    pub_assets = os.path.join(PUBLIC_DIR, "assets")
    if os.path.exists(pub_assets):
        shutil.rmtree(pub_assets)
    shutil.copytree(os.path.join(BASE_DIR, "assets"), pub_assets)

    if os.path.exists(os.path.join(BASE_DIR, "favicon.ico")):
        shutil.copy2(os.path.join(BASE_DIR, "favicon.ico"), os.path.join(PUBLIC_DIR, "favicon.ico"))

    # Remove obsolete blog.html if present so no slop pages remain
    for old_name in ["blog.html"]:
        for folder in [BASE_DIR, PUBLIC_DIR]:
            p = os.path.join(folder, old_name)
            if os.path.exists(p):
                os.remove(p)

    for filename, content in pages.items():
        with open(os.path.join(BASE_DIR, filename), "w", encoding="utf-8") as f:
            f.write(content)
        with open(os.path.join(PUBLIC_DIR, filename), "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Built {filename} (+ public/{filename})")

    clean_domain = configured_domain()
    if clean_domain:
        robots = f"User-agent: *\nAllow: /\nSitemap: {clean_domain}/sitemap.xml\n"
        urls = "\n".join(
            f"  <url><loc>{clean_domain}/{'' if fn == 'index.html' else fn}</loc></url>"
            for fn in sorted(pages.keys()) if fn != "404.html"
        )
        sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n'
    else:
        robots = "User-agent: *\nAllow: /\n"
    for folder in [BASE_DIR, PUBLIC_DIR]:
        with open(os.path.join(folder, "robots.txt"), "w", encoding="utf-8") as f:
            f.write(robots)
        if clean_domain:
            with open(os.path.join(folder, "sitemap.xml"), "w", encoding="utf-8") as f:
                f.write(sitemap)


def main():
    pages = {
        "index.html": build_home(),
        "services.html": build_services_hub(),
        "about.html": build_about(),
        "clients.html": build_clients(),
        "insights.html": build_insights(),
        "contact.html": build_contact(),
        "privacy.html": build_privacy(),
        "terms.html": build_terms(),
        "404.html": build_404(),
    }
    for s in SERVICE_PAGES:
        pages[s["slug"]] = build_service_detail(s)

    write_outputs(pages)
    print(f"Done. Generated {len(pages)} pages in root and public/.")


if __name__ == "__main__":
    main()
