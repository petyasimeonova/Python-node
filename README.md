# Countries Python and Node.js Projects

This repository contains a country-list web application implemented first with
Python FastAPI and then migrated to Node.js.

Both implementations provide the same routes:

- `/` - browser page containing the country list
- `/api/countries` - JSON array containing the countries

The projects use port `8000` by default.

## Repository layout

```text
.
├── main.py                 # FastAPI application
├── requirements.txt        # Python dependencies
└── node-countries/
	├── server.js           # Node.js application
	├── package.json        # Node.js scripts
	└── README.md           # Node-specific notes
```

## Python FastAPI project

### Prerequisites

- Python 3.10 or newer

On Windows, this project uses the Python launcher command `py`.

### Install

Run these commands from the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

### Run

```powershell
py -m uvicorn main:app --reload
```

The FastAPI server is available at:

- <http://127.0.0.1:8000/> - country list page
- <http://127.0.0.1:8000/api/countries> - JSON API
- <http://127.0.0.1:8000/docs> - interactive API documentation

Stop it with `Ctrl+C` in the terminal running Uvicorn.

### Deactivate the virtual environment

```powershell
deactivate
```

## Node.js project

The migrated implementation is in `node-countries/` and uses Node.js's built-in
`http` module, so it has no external npm dependencies.

### Prerequisites

- Node.js 18 or newer
- npm, included with Node.js

### Run with a global Node.js installation

```powershell
Set-Location node-countries
npm start
```

For automatic restarts while editing:

```powershell
npm run dev
```

### Run with the workspace-local runtime

This repository previously used a local Node.js runtime at `.node/` when Node.js
was not available on the system PATH:

```powershell
Set-Location node-countries
..\.node\node.exe server.js
```

The Node.js server is available at:

- <http://127.0.0.1:8000/> - country list page
- <http://127.0.0.1:8000/api/countries> - JSON API

Stop it with `Ctrl+C` in the terminal running Node.js.

## Switching between implementations

Only run one implementation at a time because both use port `8000` by default.
Stop the active server before starting the other one.

To use another port with Node.js:

```powershell
$env:PORT = 8001
npm start
```

To use another port with FastAPI:

```powershell
py -m uvicorn main:app --reload --port 8001
```

## Git workflow

After making changes:

```powershell
git status
git add .
git commit -m "Document Python and Node.js projects"
git push origin main
```