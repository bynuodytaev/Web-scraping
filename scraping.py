import requests
from bs4 import BeautifulSoup

URL = "https://habr.com/ru/articles/"
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")
articles = soup.find_all("article")

for article in articles:
    title_tag = article.find("h2", class_="tm-title")
    if not title_tag:
        continue
    
    link_tag = title_tag.find("a")
    title = link_tag.get_text(strip=True)
    full_link = "https://habr.com" + link_tag.get("href")
    
    time_tag = article.find("time")
    date = time_tag.get_text(strip=True) if time_tag else "Дата не указана"
    
    # Загружаем полную статью
    article_response = requests.get(full_link)
    article_soup = BeautifulSoup(article_response.text, "html.parser")
    
    # Ищем весь текст статьи (исправленный класс!)
    article_body = article_soup.find("div", class_="article-formatted-body")
    if not article_body:
        continue
    
    full_text = article_body.get_text().lower()
    
    # Проверяем ключевые слова
    for keyword in KEYWORDS:
        if keyword.lower() in full_text:
            print(f"{date} – {title} – {full_link}")
            break