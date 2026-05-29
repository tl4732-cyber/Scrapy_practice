# An Item is a container that defines the structure of the data that you want to collect.
# It’s a Python mapping, which means that you can assign values similarly to how you would with a Python dictionary.

import scrapy


class BooksItem(scrapy.Item):
    # define the fields for your item here like: name = scrapy.Field()
    _id = scrapy.Field()
    url = scrapy.Field()
    title = scrapy.Field()
    price = scrapy.Field()
    pass
