# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class HhScraperPipeline:
    def process_item(self, item, spider):
        if item.get('salary'):
            item['salary'] = item['salary'].replace('\u202f', ' ').replace('\xa0', ' ')
            # Убираем двойные пробелы
            item['salary'] = ' '.join(item['salary'].split())
        
        if item.get('company'):
            item['company'] = item['company'].strip()
        
        if item.get('company') and item['company'] in ['ООО', 'АО', 'ООО\xa0', 'АО\xa0']:
            item['company'] = 'Не указана'
        
        return item