# Sanjeevan — Emergency Aid Network

A static web app connecting distressed individuals with nearby hospitals, NGOs, care homes, PHCs, and social helpers within 5 km. Built for Patna district, Bihar.

## What this is
Sanjeevan lets anyone anonymously report a person in distress and instantly find the nearest help resources. No login, no tracking, no data stored.

## Folder structure
```
sanjeevan/
├── index.html           Main app (all 4 pages)
├── README.md            This file
├── netlify.toml         Netlify deployment config
├── assets/
│   ├── favicon.ico      Browser tab icon (replace with your own)
│   └── logo.svg         Sanjeevan logo SVG
└── data/
    ├── resources.json        Live data used by the app
    └── patna_centers.xlsx    Master spreadsheet (source of truth)
```

## How to update resource data
1. Open `data/patna_centers.xlsx` in Excel or Google Sheets
2. Add/edit rows — columns are: name, type, locality, address, lat, lon, phone
3. Export as JSON and replace `data/resources.json`
   OR use the Python script below:

```bash
python3 scripts/export_json.py
```

## How to run locally
Just open `index.html` in any browser. No server needed.
On a Mac: `open index.html`
On Windows: double-click `index.html`

**Note**: GPS may not work when opening a local file directly.
Use a local server for GPS testing:
```bash
# Python (built in)
python3 -m http.server 8000
# Then open: http://localhost:8000
```

## How to deploy
1. Go to netlify.com → sign up free
2. Drag the entire `sanjeevan/` folder onto the dashboard
3. Netlify gives you a URL like `sanjeevan.netlify.app`
4. To update: drag the folder again — it replaces the old version

## Adding phone numbers
Open `data/patna_centers.xlsx`, fill in the `phone` column for each resource, re-export to `data/resources.json`. Priority order: Hospitals → PHCs → Care Homes → NGOs.

## Tech stack
- Pure HTML/CSS/JavaScript — no frameworks, no build step
- Data: embedded JSON (341 resources)
- Geocoding: OpenStreetMap Nominatim (free, no API key)
- Hosting: Netlify (free tier)

## Contact / maintainer
Project: Sanjeevan Social Impact Network
Location: Dinapore, Patna, Bihar
