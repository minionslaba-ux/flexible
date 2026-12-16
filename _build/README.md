# Flexible LLC website

A static site with no dependencies. GitHub Pages or any hosting serves it as is.

| Address | Page |
|---|---|
| `/` | home (English, main language); domain flexiblellc.com (file `CNAME`) |
| `/catalog/`, `/catalog/<section>/` | catalog and sections, with search |
| `/products/<slug>/` | product card |
| `/about/`, `/contacts/` | about the company, contacts and company details |
| `/ka/…` | the same pages in Georgian |

## How to change and rebuild

- Contacts, domain, form address, featured products: `CONFIG` in `_build/ui.py`.
- Interface text in both languages: `UI` in `_build/ui.py`.
- Products and sections (en / ka): `_build/catalog.json`. Images are in `assets/img/`.
- Styles and scripts: `assets/site.css`, `assets/site.js`.

```bash
python3 _build/build.py
```

You only need Python 3. The build takes about a second and writes every page, `sitemap.xml`, `robots.txt` and `404.html`.

## Requests

If `CONFIG['lead_url']` is set, the form sends JSON to that address with a POST request. If it is empty, the form opens the visitor's mail app with a ready-made email to `CONFIG['email']`.
