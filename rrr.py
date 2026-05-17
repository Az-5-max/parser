import requests
from bs4 import BeautifulSoup

KEYWORDS = ['язык', 'фото', 'web', 'английский', 'нейросеть', 'книги']
URL = 'https://habr.com/ru/articles/'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

response = requests.get(URL, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, 'html.parser')
articles = soup.find_all('article')

for article in articles:
    time_tag = article.find('time')
    if not time_tag:
        continue
    date = time_tag.get('datetime', '')[:10]

    title_tag = article.find('h2')
    if not title_tag:
        continue
    title = title_tag.get_text(strip=True)

    link_tag = title_tag.find('a')
    if not link_tag:
        continue
    link = link_tag.get('href')
    if not link.startswith('http'):
        link = 'https://habr.com' + link

    preview_text = ''
    for p in article.find_all('p'):
        preview_text += p.get_text(strip=True) + ' '

    if any(keyword.lower() in preview_text.lower() for keyword in KEYWORDS):
        print(f"{date} – {title} – {link}")