from fastapi import FastAPI
from fastapi.responses import HTMLResponse


app = FastAPI(title="Countries API")

COUNTRIES = [
    "Argentina",
    "Australia",
    "Brazil",
    "Canada",
    "Egypt",
    "France",
    "Germany",
    "India",
    "Italy",
    "Japan",
    "Mexico",
    "Nigeria",
    "South Africa",
    "Spain",
    "United Kingdom",
    "United States",
]


@app.get("/api/countries")
def list_countries() -> list[str]:
    return COUNTRIES


@app.get("/", response_class=HTMLResponse)
def countries_page() -> str:
    country_items = "".join(f"<li>{country}</li>" for country in COUNTRIES)
    return f"""
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Countries</title>
        <style>
          :root {{ color-scheme: light; font-family: Georgia, serif; }}
          body {{ margin: 0; min-height: 100vh; background: #f4efe6; color: #21312b; }}
          main {{ max-width: 760px; margin: 0 auto; padding: 72px 24px; }}
          p {{ color: #64736c; font: 16px/1.5 system-ui, sans-serif; }}
          ul {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; padding: 0; list-style: none; }}
          li {{ padding: 18px; border-left: 4px solid #d17a4a; background: #fffaf2; box-shadow: 0 3px 12px #21312b12; font-size: 19px; }}
          a {{ color: #b4512d; font: 14px system-ui, sans-serif; }}
        </style>
      </head>
      <body>
        <main>
          <p>FASTAPI / COUNTRIES</p>
          <h1>Countries of the world</h1>
          <p>A small FastAPI project serving a country list as a page and JSON API.</p>
          <ul>{country_items}</ul>
          <a href="/api/countries">View JSON endpoint</a>
        </main>
      </body>
    </html>
    """