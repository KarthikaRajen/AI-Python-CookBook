import requests
from bs4 import BeautifulSoup
import os

for i in range(1,11):
    filename = f'hacker_news.html_{i}.html'
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            print('File already exists, loading HTML from file ...')
            html = file.read()
    else:
        print('File not found, generating HTML ...')
        url = 'https://www.hacker-new.info/blog/'
        response = requests.get('https://news.ycombinator.com')
        html = response.text

        with open('hacker_news.html', 'w') as file:
            file.write(html)

    soup = BeautifulSoup(html, 'html.parser')

    #print(soup.select('span.titleline > a'))

    titles = [el.text for el in soup.select('span.titleline > a')]

    urls =  [el.get('href') for el in soup.select('a[href]')]

    articles = []

    for title, url in zip(titles, urls):
        articles.append({'title': title, 'url': url})

    print(articles)