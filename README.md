# Content Monitor with Playwright

A simple and practical **web content monitoring** project built with **Playwright** and Python.

The script monitors a webpage, saves a snapshot of its content, and compares future runs to detect **any meaningful changes**.  
It’s designed as a **portfolio-ready automation project**, focused on clarity, reliability, and clean architecture.

This project is ideal for use cases like:
- Monitoring landing pages
- Detecting content updates
- Tracking website changes over time
- Basic compliance or audit checks

---

## Features

- Web automation with **Playwright**
- Automatic waiting (no `sleep` hacks)
- Snapshot-based content storage
- Change detection between runs
- Clear terminal feedback
- Simple, modular project structure
- No proxies, APIs, or heavy dependencies

---

## Project Structure

```
content-monitor/
│
├── docs/
│   └── screenshots/
│       └── image.png
│
├── snapshots/
│   └── books_homepage.txt    # Generated automatically
│
├── src/
│   ├── main.py        # Entry point (orchestrates the flow)
│   ├── scraper.py    # Web scraping logic (Playwright)
│   ├── storage.py    # Snapshot save/load logic
│   └── comparer.py   # Text comparison logic
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## How It Works

1. **`scraper.py`**
   - Opens a Chromium browser using Playwright
   - Loads the target URL
   - Extracts the full visible text from the page

2. **`storage.py`**
   - Saves the extracted content as a text snapshot
   - Loads previous snapshots for comparison

3. **`comparer.py`**
   - Compares the previous snapshot with the current one
   - Determines whether the page content has changed

4. **`main.py`**
   - Controls the execution flow
   - On first run, saves the initial snapshot
   - On subsequent runs, detects and reports changes

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Yllodido3d/content-monitor.git
cd content-monitor
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Playwright browsers

```bash
playwright install
```

---

## Running the Project

From the project root:

```bash
python src/main.py
```

### What happens:
- The page content is scraped
- If no snapshot exists, one is created
- If a snapshot exists, the content is compared
- The terminal reports whether a change was detected

---

## Example Output

First run:
```
[INFO] Scraping page...
[INFO] First run detected. Saving snapshot.
```

Subsequent runs:
```
[INFO] Scraping page...
[CHANGE DETECTED]
```

or

```
[INFO] Scraping page...
[NO CHANGE]
```

---

## Notes

- This project uses **https://books.toscrape.com** as a test website.
- No authentication, proxies, or captchas are required.
- The architecture is intentionally simple and reusable.
- Designed to demonstrate **real-world automation logic**, not just scraping.

---

## License

MIT License – free to use, modify, and include in your portfolio.

