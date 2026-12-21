import sys
import os
import json

# Add the app root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

# Now we can import the 'app' object from our source code
from src.app import app
from src.fileObject import File
from src.cacheObject import Cache


def test_make_group(tmp_path):
	file = File();
	cache = Cache();

	file.setUpload(os.path.join(str(tmp_path), 'files/'));
	cache.setCache(os.path.join(str(tmp_path), 'cache/'));
	cache.setUpload(os.path.join(str(tmp_path), 'files/'));

	app.config["SECRET_KEY"] = "test-secret";

	client = app.test_client();

	response = client.get('/makeGroup/testing');

	assert response.status_code == 200;

	cache.appendGroup('general');


	response = json.loads(client.get('/grouplist').get_data(as_text=True));

	assert response[0]['name'] == "general"
	assert response[1]['name'] == "testing"

