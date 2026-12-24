# Using Python for automation

Exercises from the LinkedIn Learning course by Sam Pettus. [View my certificate](course-certification/Using%20Python%20for%20Automation.pdf).

## Exercises

| Folder | What it covers |
|---|---|
| `auto-organize-directory/` | Sorting files into folders by type |
| `automate-fileIO/` | Splitting records into pass and fail files |
| `automate-terminal-commands/` | Running another program with `subprocess` |
| `automating-api-calls/` | Making API requests, with and without a key |
| `beautiful-soup-web-scraping/` | Scraping websites with Requests and Beautiful Soup |
| `selenium-web-browsing/` | Filling in forms, dragging and dropping, and waiting for a page with Selenium |

## Setup

```bash
pip install requests beautifulsoup4 selenium
```

The Selenium scripts also need Chrome and ChromeDriver.

## Before you run them

- `fileIO.py` uses file paths from my computer. Change them to yours.
- `watherApiKey.py` needs your own [OpenWeather](https://openweathermap.org/api) API key in the `OPENWEATHER_API_KEY` environment variable.
- `organize.py` does not run as written, because it calls `os.path` as a function. Use `pathlib.Path` instead. It moves every file in the current folder, so test it on copies.
- The web scripts are from 2020, and the sites they use may have changed.
