# Zyntra Website

Responsive, multi-page static website generated from `build_site.py` and `site_data.py`.

## Pages

- Home: `index.html`
- Services directory: `services.html`
- Website development: `web-development.html`
- Application development: `app-development.html`
- Social media marketing: `digital-marketing.html` (existing URL retained)
- SEO, GEO, and AEO: `seo-services.html`, `geo-services.html`, `aeo-services.html`
- Meta and Google Ads: `meta-ads.html`, `google-ads.html`
- AI automation and AI chatbots/voice agents: `ai-solutions.html`, `ai-chatbots-voice.html`
- About, partnerships, insights, and contact: `about.html`, `clients.html`, `insights.html`, `contact.html`
- Privacy, terms, and 404: `privacy.html`, `terms.html`, `404.html`

All pages and assets are generated to both the project root and `public/`:

```bash
python3 build_site.py
```

## Search metadata

Each page has a unique title and description. The generator emits Organization structured data on every page and Service structured data on service pages. It writes a crawl-permitting `robots.txt`; when an HTTPS custom origin is configured in `CUSTOM_DOMAIN`, it also adds canonical and Open Graph URLs, adds the site URL and logo to Organization data, and generates an absolute-URL `sitemap.xml` plus a sitemap directive in `robots.txt`.

Set `CUSTOM_DOMAIN` to the HTTPS origin only, for example `https://example.com`. Do this after the custom domain is connected and HTTPS is confirmed. The generator rejects non-HTTPS or path-bearing values.

## Launch checklist

- [x] Zyntra favicon files are installed and referenced by generated pages.
- [x] Privacy Policy and Terms and Conditions pages exist.
- [x] No customer testimonials or performance metrics are used.
- [x] Internal links and local asset references were checked; responsive layouts were reviewed at desktop, tablet, and mobile widths.
- [ ] Connect and verify the custom domain and HTTPS.
- [ ] Configure `CUSTOM_DOMAIN`, regenerate, then verify canonical URLs, `robots.txt`, and `sitemap.xml` on the deployed domain.
- [ ] Review the Privacy Policy and Terms and Conditions for the actual business, jurisdiction, and services.
- [ ] Connect inquiry forms to a working backend. The current forms open a draft in the visitor's email client; they do not submit to a server.
- [ ] Verify the deployed favicon, indexing access, and Search Console ownership after domain setup.
- [ ] Complete a final deployed-page, device, accessibility, and browser-console review before launch.
