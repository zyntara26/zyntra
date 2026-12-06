# Zyntara

Zyntara provides website and application development, digital marketing, SEO, GEO, AEO, paid advertising, and practical AI automation services.

## Website

This repository contains a multi-page static website.

| Page | File |
| --- | --- |
| Home | `index.html` |
| About | `about.html` |
| Services | `services.html` |
| AI solutions | `ai-solutions.html` |
| Website development | `web-development.html` |
| Application development | `app-development.html` |
| Digital marketing | `digital-marketing.html` |
| SEO | `seo-services.html` |
| GEO | `geo-services.html` |
| AEO | `aeo-services.html` |
| Meta Ads | `meta-ads.html` |
| Google Ads | `google-ads.html` |
| Insights | `blog.html` |
| Contact | `contact.html` |
| Privacy Policy | `privacy.html` |
| Terms and Conditions | `terms.html` |
| Not found | `404.html` |

## Design principles

The current design direction is editorial and restrained:

- Light neutral surfaces, dark readable typography, and a limited blue accent.
- Clear hierarchy, deliberate whitespace, and square-cornered controls.
- No purple gradients, pill-shaped UI, decorative icon glyphs, cursor effects, or excessive scroll animation.
- No fabricated reviews, testimonials, case studies, customer logos, ratings, or performance metrics.
- No embedded video players.
- No simulated form-success messages. A form must not claim that a message was delivered unless a real backend confirms it.

Shared presentation rules live in `assets/css/zyntara-editorial.css`. Content-integrity rules live in `assets/js/content-integrity.js`. The standalone favicon is `favicon.svg`. The build script applies these assets to generated pages.

## Technology

- Semantic HTML
- Tailwind CSS via CDN
- Vanilla JavaScript
- Python static-site builder

## Build

Run:

```bash
python3 build_site.py
```

The builder writes the HTML pages and synchronizes the static output to `public/`.

## Launch gate

The site must not be published until all of the following are verified:

- A custom domain is connected and HTTPS is working.
- The favicon is visible in browser tabs and social previews.
- Any platform or builder “made with AI” label is removed.
- Privacy Policy and Terms and Conditions have been reviewed against the actual business, data flows, vendors, and applicable law.
- Contact forms are connected to a real destination and tested end to end.
- Every page is checked on mobile and desktop, all links and assets resolve, and there are no console or accessibility errors.
- No fabricated customer proof or unsupported claims remain.

A successful static build is not approval to launch.
