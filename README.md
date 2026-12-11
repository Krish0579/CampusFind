# CampusFind

A simple lost-and-found web app for college campuses built with Flask, HTML, and CSS. It gives students one place to check found belongings, browse lost item reports, and connect with whoever picked them up.

## What's in here right now

- **Home page (`/`)**: Landing page with quick buttons to jump to lost or found item reporting.
- **About & contact page (`/about`)**: Overview of CampusFinder along with email and phone contact details.
- **Lost & found board (`/lost`)**: Search bar, Lost/Found filter tabs, summary stats, and a responsive card grid of reported campus items.
- **Report item form (`/found`)**: Submission form (`templates/lost.html`) with item name, category, date, last seen location, description, and optional image upload.
- **Database stub (`database.py`)**: Reserved for wiring up persistent storage next.

## Tech stack

- Python 3.11 + Flask 3.1.3
- Jinja2 templates (`templates/`)
- Plain CSS with Flexbox and CSS Grid (`static/style.css`)

## Project structure

```text
CampusFind/
├── app.py                  # Flask routes (/, /about, /lost, /found)
├── database.py             # Database module (work in progress)
├── requirements.txt        # Python dependencies
├── static/
│   └── style.css           # Styles for home, about, and report pages
└── templates/
    ├── index.html          # Home page
    ├── items.html          # About & contact page served at /about
    ├── report.html         # Lost & found items board served at /lost
    ├── lost.html           # Report lost/found item form served at /found
    └── about.html          # Standalone about template
```

## Running it locally

1. Clone the repo and move into the folder:

   ```bash
   git clone https://github.com/Krish0579/CampusFind.git
   cd CampusFind
   ```

2. Create a virtual environment and install Flask:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Start the Flask dev server:

   ```bash
   python app.py
   ```

4. Open `http://127.0.0.1:5000` in your browser.

## Next things to add

- Connect `database.py` (SQLite) and handle `POST /found` so submitted reports are saved instead of hardcoded in HTML.
- Add the `/contact` route or link it to the contact section.
- Hook up the search bar and `All / Lost / Found` filter buttons with JavaScript or backend queries.
