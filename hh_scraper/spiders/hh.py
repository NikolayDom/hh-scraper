import scrapy
from hh_scraper.items import HhScraperItem

class HhSpider(scrapy.Spider):
    name = "hh"
    allowed_domains = ["hh.ru"]
    start_urls = ["https://hh.ru/search/vacancy?text=python&area=1"]
    
    custom_settings = {
        'CONCURRENT_REQUESTS_PER_DOMAIN': 1,
        'DOWNLOAD_DELAY': 2,
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        # Отключено для обхода ограничений robots.txt (hh.ru блокирует парсинг по User-Agent).
        # Установлена вежливая задержка 2 сек, чтобы не нагружать сервер.
        'ROBOTSTXT_OBEY': False
    }

    def parse(self, response):
        hh = response.css('[data-qa="vacancy-serp__vacancy"]')
        
        for vacancy in hh:
            title = vacancy.css('[data-qa="serp-item__title-text"]::text').get()
            company = vacancy.css('[data-qa="vacancy-serp__vacancy-employer-text"]::text').get()
            salary_parts = vacancy.xpath('.//span[contains(@class, "magritte-text_style-primary") and contains(@class, "magritte-text_typography-label-1-regular")]//text()').getall()
            salary = " ".join(salary_parts).strip() if salary_parts else "Не указана"
            vacancy_id = vacancy.css('::attr(id)').get()
            link = f"https://hh.ru/vacancy/{vacancy_id}"
            
            item = HhScraperItem()
            item['title'] = title
            item['company'] = company
            item['salary'] = salary
            item['link'] = link
            yield item 

        next_page = response.css('[data-qa="pager-next"]::attr(href)').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse) 