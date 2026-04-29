import scrapy
from scrapy_project.items import HotelItem

cities = [
"Mont Saint Michel","St Malo","Bayeux","Le Havre","Rouen","Paris",
"Amiens","Lille","Strasbourg","Chateau du Haut Koenigsbourg","Colmar",
"Eguisheim","Besancon","Dijon","Annecy","Grenoble","Lyon",
"Gorges du Verdon","Bormes les Mimosas","Cassis","Marseille",
"Aix en Provence","Avignon","Uzes","Nimes","Aigues Mortes",
"Saintes Maries de la mer","Collioure","Carcassonne","Ariege",
"Toulouse","Montauban","Biarritz","Bayonne","La Rochelle"
]

class HotelsSpider(scrapy.Spider):
    name = "hotels"

    def start_requests(self):
        for city in cities:
            # Ajout de paramètres pour stabiliser la requête
            url = f"https://www.booking.com/searchresults.html?ss={city}&lang=fr-fr&sb_lp=1"
            yield scrapy.Request(
                url=url,
                callback=self.parse,
                meta={"city": city}
            )

    def parse(self, response):
        city = response.meta["city"]

        hotels = response.css("div[data-testid='property-card']")[:5]

        for hotel in hotels:
            item = HotelItem()

            item["city"] = city
            item["hotel_name"] = hotel.css("div[data-testid='title']::text").get()
            item["hotel_url"] = hotel.css("a[data-testid='title-link']::attr(href)").get()
            item["hotel_score"] = hotel.css("div[data-testid='review-score']::text").get()

            yield item