import sys
import os
import html5lib

# Add the app root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

# Now we can import the 'app' object from our source code
from src.app import app

'''
def test_html_has_no_errors():
	html = app.test_client().get("/").get_data(as_text=True)

	parser = html5lib.HTMLParser(strict=True)
	parser.parse(html)   # raises ParseError if the HTML is broken
'''
