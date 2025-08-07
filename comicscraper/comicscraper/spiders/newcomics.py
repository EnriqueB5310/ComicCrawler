import scrapy


class NewcomicsSpider(scrapy.Spider):
    name = "newcomics"
    allowed_domains = ["infinityflux.net"]
    start_urls = ["https://infinityflux.net/collections/new-releases?srsltid=AfmBOooQcjwYdJ7OKrwRxx6boomKCu-L3Cn4OEPA13-qFb923QLgq_qQ"]

    def parse(self, response):
        comics = response.css('a.product-grid-item__title.font-heading::text').getall()

        for comic in comics:
            yield{'title': comic}
        
