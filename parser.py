import requests
from bs4 import BeautifulSoup
import json
event_links = []

cat  = requests.get("https://ticketpro.by/ru/bilety-v-teatr")
soup = BeautifulSoup(cat.content, 'html.parser')

max_price= 0.0
min_price = float("inf")
med_price = 0.0

all_prices = []
cheapest_event = ""
expensive_event = ""

locs=dict()

links = soup.find_all("a", class_="group/eventCard")
for link in links:
    try:
        event_links.append(link.get("href"))
        event = requests.get("https://ticketpro.by/"+link.get("href"))
        soup = BeautifulSoup(event.content, 'html.parser')
        script = soup.find("script", type="application/ld+json")

        event_data = json.loads(script.string)

        name = event_data["@graph"][0]["name"]
        print("Название:", name)
        print("Дата старта:", event_data["@graph"][0]["startDate"])

        location = event_data["@graph"][0]["location"]["name"]
        if locs.get(location):
            locs[location] += 1
        else:
            locs[location] = 1

        print("Место:", location)

        price = event_data["@graph"][0]["offers"]["price"]
        all_prices.append(float(price))

        if float(price) > float(max_price):
            max_price = price
            expensive_event = name

        if float(price) < float(min_price):
            min_price = price
            cheapest_event = name

        print("Цена: ", price)
        print("Возраст: ", event_data["@graph"][0]["typicalAgeRange"])
    except Exception as e:
        print(f"Ошибка  {link}: {e}")

if all_prices:
    med_price = sum(all_prices) / len(all_prices)

busiest_loc = max(locs, key=locs.get) if locs else "Не найдено"

report = f"""
Мин стоимость билета: {min_price} 
Макс стоимость билета: {max_price} 
Средняя стоимость билета: {med_price:.2f} 
дорогое мероприятие: {expensive_event} ({max_price} )
Дешевое мероприятие: {cheapest_event} ({min_price} )
Самая загруженная площадка: {busiest_loc} ({locs.get(busiest_loc, 0)} мероприятий)"""

print(report)

with open("result.txt", "w", encoding="utf-8") as f:
    f.write(report)



