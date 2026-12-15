import requests
from bs4 import BeautifulSoup
import json
event_links = []

cat  = requests.get("https://ticketpro.by/ru/bilety-na-koncert")
soup = BeautifulSoup(cat.content, 'html.parser')

max_price= 0.0
min_price = 100.0
med_price = 0.0

locs=dict()

links = soup.find_all("a", class_="group/eventCard")
for link in links:
    event_links+=link.get("href")
    event = requests.get("https://ticketpro.by/"+link.get("href"))
    soup = BeautifulSoup(event.content, 'html.parser')
    script = soup.find("script", type="application/ld+json")

    event_data = json.loads(script.string)
    #print(event_data)
    print("Название:", event_data["@graph"][0]["name"])
    print("Дата старта:", event_data["@graph"][0]["startDate"])
    location = event_data["@graph"][0]["location"]["name"]
    if locs.get(location):
        locs[location] += 1
    else:
        locs[location] = 1
    print("Место:", location)
    price = event_data["@graph"][0]["offers"]["price"]
    if float(price) > float(max_price):
        max_price = price
    if float(price) < float(min_price):
        min_price = price

    print("Цена: ", price)
    print("Возраст: ", event_data["@graph"][0]["typicalAgeRange"])





