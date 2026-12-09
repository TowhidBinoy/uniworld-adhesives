# Uniworld Adhesives & Sealants — Official Corporate & B2B Platform

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.x-092E20?style=flat-square&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.x-38B2AC?style=flat-square&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![ISO 9001:2015](https://img.shields.io/badge/Quality-ISO_9001%3A2015_Certified-AB0716?style=flat-square)](#)

Official corporate web platform, technical product catalog, and B2B quotation portal for **Uniworld Adhesives & Sealants**—an ISO 9001:2015 certified Bangladeshi manufacturer of industrial adhesives, silicone sealants, surface primers, cleaners, and non-toxic pest traps serving all 64 districts across Bangladesh.

---

## Key Features

- **19 Industrial & Trade Grades Catalog:** Dynamic filtering by product line (*Footwear*, *Furniture*, *Hardware*, *Primers & Cleaners*) and 6 industrial sectors with detailed technical data sheets, viscosity metrics, and pack size options.
- **Interactive Technical Spec Matrix:** Side-by-side viscosity spectrum (`80 cPs` to `3,800 cPs`), PU bond strength benchmarks (`9–10 kgf` at 1 hr, `20–22 kgf` at 12–14 hrs), and substrate compatibility guides.
- **B2B Quotation & Sample Request System:** AJAX-powered product inquiry and bulk quotation modals with international phone validation and CSRF protection.
- **Technical SEO & Schema Architecture:** Built-in `Organization`, `LocalBusiness`, `Product`, and `FAQPage` JSON-LD structured data, dynamic XML sitemap, canonical URLs, and `robots.txt`.
- **Performance & Media Optimization:** All product assets optimized in `.webp` format with responsive mobile-first UI and dual Google Maps integration (Dhaka Head Office & Rupganj Manufacturing Plant).

---

## Tech Stack

- **Backend:** Python 3.11+, Django, Django ORM
- **Frontend:** HTML5, Tailwind CSS, Vanilla JavaScript (ES6+), Swiper.js, AOS, `intl-tel-input`
- **Database:** SQLite3 (Development/Staging) / PostgreSQL-ready (Production)
- **Static & Media Handling:** WhiteNoise, Optimized WebP Assets
- **Deployment:** Gunicorn / WSGI (`Procfile` configured for Railway & Linux VPS)

---

## Project Structure

```text
uniworldweb/
├── uniworld/               # Core Django settings, URLs, WSGI/ASGI config
├── product/                # Main app: models, views, sitemaps, inquiry endpoints
├── templates/              # Responsive Django HTML templates & reusable includes
├── static/                 # Static CSS, JS, and optimized WebP product images
├── media/                  # Uploaded blog images & downloadable PDF catalogues
├── seed_real_products.py   # Idempotent database seeder for categories, products & contacts
├── requirements.txt        # Python dependencies
├── Procfile                # Production Gunicorn & startup command configuration
└── manage.py               # Django CLI utility
