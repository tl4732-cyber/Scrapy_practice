import unittest
from scrapy.http import HtmlResponse, Request
from books.spiders.book import BookSpider
from books.items import BooksItem


class BookSpiderTest(unittest.TestCase):
    """Test cases for the BookSpider."""

    def setUp(self):
        """Initialize the spider for testing."""
        self.spider = BookSpider()

    def test_parse_scrapes_all_items(self):
        """Test if the spider scrapes books and pagination links."""
        # Mock HTML response simulating books.toscrape.com
        html = """
        <html>
            <body>
                <article class="product_pod">
                    <h3><a title="Book 1" href="book1.html"></a></h3>
                    <p class="price_color">$10.00</p>
                </article>
                <article class="product_pod">
                    <h3><a title="Book 2" href="book2.html"></a></h3>
                    <p class="price_color">$20.00</p>
                </article>
                <li class="next"><a href="/page/2/"></a></li>
            </body>
        </html>
        """
        response = HtmlResponse(
            url="https://books.toscrape.com/",
            body=html.encode("utf-8"),
            encoding="utf-8"
        )

        # Parse response and separate items from requests
        book_items = []
        pagination_requests = []

        for result in self.spider.parse(response):
            if isinstance(result, BooksItem):
                book_items.append(result)
            elif isinstance(result, Request):
                pagination_requests.append(result)

        # There should be two book items and one pagination request
        self.assertEqual(len(book_items), 2)
        self.assertEqual(len(pagination_requests), 1)

    def test_parse_scrapes_correct_book_information(self):
        """Test if the spider scrapes the correct information for each book."""
        html = """
        <html>
            <body>
                <article class="product_pod">
                    <h3><a title="Test Book Title" href="book.html"></a></h3>
                    <p class="price_color">$15.99</p>
                </article>
            </body>
        </html>
        """
        response = HtmlResponse(
            url="https://books.toscrape.com/",
            body=html.encode("utf-8"),
            encoding="utf-8"
        )

        book_items = [item for item in self.spider.parse(
            response) if isinstance(item, BooksItem)]

        # Check that the title is correctly scraped
        self.assertEqual(len(book_items), 1)
        self.assertEqual(book_items[0]["title"], "Test Book Title")
        self.assertEqual(book_items[0]["price"], "$15.99")

    def test_parse_creates_pagination_request(self):
        """Test if the spider creates a pagination request correctly."""
        html = """
        <html>
            <body>
                <article class="product_pod">
                    <h3><a title="Book 1" href="book.html"></a></h3>
                    <p class="price_color">$10.00</p>
                </article>
                <li class="next"><a href="/page/2/"></a></li>
            </body>
        </html>
        """
        response = HtmlResponse(
            url="https://books.toscrape.com/",
            body=html.encode("utf-8"),
            encoding="utf-8"
        )

        pagination_requests = [req for req in self.spider.parse(
            response) if isinstance(req, Request)]

        # Should have one pagination request
        self.assertEqual(len(pagination_requests), 1)
        self.assertIn("/page/2/", pagination_requests[0].url)

    def test_parse_no_pagination_when_no_next_page(self):
        """Test that no pagination request is created when there's no next page."""
        html = """
        <html>
            <body>
                <article class="product_pod">
                    <h3><a title="Book 1" href="book.html"></a></h3>
                    <p class="price_color">$10.00</p>
                </article>
            </body>
        </html>
        """
        response = HtmlResponse(
            url="https://books.toscrape.com/page/last/",
            body=html.encode("utf-8"),
            encoding="utf-8"
        )

        pagination_requests = [req for req in self.spider.parse(
            response) if isinstance(req, Request)]

        # Should have no pagination request since there's no "next" link
        self.assertEqual(len(pagination_requests), 0)


if __name__ == "__main__":
    unittest.main()
