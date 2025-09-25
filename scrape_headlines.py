import requests
from bs4 import BeautifulSoup

def scrape_headlines(url, output_file="headlines.txt"):
    try:
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status() 

        soup = BeautifulSoup(response.text, "html.parser")

        headlines = []
        for h2 in soup.find_all("h2"):
            text = h2.get_text(strip=True)
            if text:
                headlines.append(text)

        with open(output_file, "w", encoding="utf-8") as f:
            for line in headlines:
                f.write(line + "\n")

        print(f"✅ {len(headlines)} headlines saved to {output_file}")

    except Exception as e:
        print("❌ Error:", e)


if __name__ == "__main__":
    news_url = "https://www.bbc.com/news"
    scrape_headlines(news_url)