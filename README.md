
A simple Python script to scrape top news headlines from a news website and save them to a `.txt` file.

 Tools Used
    Python
    [requests](https://docs.python-requests.org/)
    [BeautifulSoup (bs4)](https://www.crummy.com/software/BeautifulSoup/)

 How It Works
    1. Fetches the HTML content of the target news site.
    2. Parses `<h2>` tags (common for headlines).
    3. Extracts and saves them into `headlines.txt`.

 Usage
    1. Clone this repo or copy `scrape_headlines.py`.
    2. Install dependencies:
        bash
          pip install requests beautifulsoup4

 Run the script
    python scrape_headline.py
    check the saved headline in headlines.txt .
