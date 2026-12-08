# Zyntara — Digital Growth, AI & Creative Media

Zyntara brings digital experiences, growth strategy, AI automation and creative media together.

## Website pages

| Page | Purpose |
| --- | --- |
| [Home](index.html) | Brand introduction and service overview |
| [Services](services.html) | Service directory |
| [Work](work.html) | Capability and portfolio preview |
| [Video Editing](video-editing.html) | YouTube, short-form, cinematic and brand editing |
| [Video Promotion](video-promotion.html) | Video distribution and campaign strategy |
| [About](about.html) | Company information |
| [Contact](contact.html) | Project enquiries |
| [AI Solutions](ai-solutions.html) | Chatbots, voice agents and automation |
| [Website Development](web-development.html) | Website and web experience services |
| [Application Development](app-development.html) | Application development |
| [Digital Marketing](digital-marketing.html) | Digital growth services |
| [SEO](seo-services.html) | Search optimization |
| [GEO](geo-services.html) | Generative engine optimization |
| [AEO](aeo-services.html) | Answer engine optimization |
| [Meta Ads](meta-ads.html) | Meta advertising |
| [Google Ads](google-ads.html) | Google advertising |
| [Blog](blog.html) | Insights |
| [Privacy](privacy.html) | Privacy information |
| [Terms](terms.html) | Terms |
| [404](404.html) | Not found page |

## Technology

- Static multi-page HTML
- Tailwind CSS CDN for existing page utility classes
- Vanilla JavaScript
- Shared Apple-inspired visual layer in `assets/css/apple.css`
- Progressive enhancement and reduced-motion support in `assets/js/apple.js`
- Original SVG brand and section graphics under `assets/images/`

## Render deployment

This repository is configured as a Render Static Site through `render.yaml`.

- **Runtime:** Static
- **Build command:** `python3 prepare_site.py`
- **Publish directory:** `public`
- **Auto deploy:** Commit to the service's linked branch

The build script copies the root HTML pages and assets into `public/`, applies the shared visual layer to the generated copies, and leaves the root source HTML files unchanged.

### Render service settings

If the existing Render service is not managed by this Blueprint, open its Dashboard → **Settings** and ensure:

- **Branch:** `main` (or the branch you intentionally use for production)
- **Build Command:** `python3 prepare_site.py`
- **Publish Directory:** `public`
- **Auto-Deploy:** On Commit

After changing these settings, trigger **Manual Deploy → Deploy latest commit** once.

## Local build check

Requires Python 3. Run:

```bash
python3 -m py_compile prepare_site.py
python3 prepare_site.py
```

The generated static site will be in `public/`.

## Forms

The legacy enquiry forms do not currently have a configured server-side submission endpoint. The site deliberately does not show a successful submission state for those forms. Connect a real form endpoint before accepting enquiries online; meanwhile, use the published direct contact options.

## Deployment workflow

1. Make changes on a feature branch.
2. Open and review a pull request against `main`.
3. Wait for the static build check to pass.
4. Merge only after reviewing the preview.
5. Render deploys the linked production branch when auto-deploy is enabled.
