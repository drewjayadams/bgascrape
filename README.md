# Illinois Answers Scraper

A small Selenium script that walks the **Investigations** index on `illinoisanswers.org`, opens each story, and saves basic metadata, full text, and outbound links to `output.csv`.

---

## What it collects

For every story on the index pages:

- **title** — headline text  
- **byline** — byline shown on the listing card  
- **date** — date shown on the listing card  
- **storyCopy** — full article text from `div.entry-content` (newlines removed)  
- **linkDict** — stringified list of `"link text: href"` pairs from links inside article paragraphs

It also attempts to close the site’s newsletter/popup when it appears.

---

## Requirements

- **Python 3.9+**
- **Google Chrome** (current stable)
- Python packages:
  - `selenium`
  - `pandas`
  - *(optional)* `undetected-chromedriver` if the site starts blocking standard Selenium

Install:

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install --upgrade pip
pip install selenium pandas undetected-chromedriver
