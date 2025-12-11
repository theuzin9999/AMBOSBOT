# Keep-Alive Bot

## Overview
A Python background worker that uses Playwright to keep websites open and periodically refresh them. This is designed to keep Netlify sites active by maintaining open browser sessions and refreshing every 2 hours.

## Project Structure
- `main.py` - Main application script that launches Chromium browser and manages website sessions
- `requirements.txt` - Python dependencies (playwright)
- `procfile` - Heroku-style process file (for reference)

## How It Works
1. Launches a headless Chromium browser using Playwright
2. Opens two Netlify websites in separate tabs
3. Keeps the browser sessions open indefinitely
4. Refreshes each page every 2 hours (7200 seconds) to maintain activity

## Configuration
- `URLS` - List of URLs to keep alive (in main.py)
- `INTERVALO` - Refresh interval in seconds (default: 7200 = 2 hours)

## Dependencies
- Python 3.11
- playwright (Python package)
- System libraries for Chromium (nspr, nss, X11 libs, mesa, gtk3, libxkbcommon, etc.)

## Running
The Worker workflow runs `python main.py` which starts the background browser automation process.
