import sys
import os
import io

# Add the app root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

# Now we can import the 'app' object from our source code
from src.app import app
from src.fileObject import File
from src.cacheObject import Cache


def test_filelist_route(tmp_path):
	file = File();
	cache = Cache();

	file.setUpload(os.path.join(str(tmp_path), 'files/'));
	cache.setCache(os.path.join(str(tmp_path), 'cache/'));
	cache.setUpload(os.path.join(str(tmp_path), 'files/'));
	
	app.config["SECRET_KEY"] = "test-secret"

	client=app.test_client()

	response=client.get('/filelist')
	assert response.status_code == 404

	response = client.post(
	    "/upload/testing",
	    data={"file": (io.BytesIO(b"i use arch btw"), "test.txt")},
	    content_type="multipart/form-data")

	assert response.status_code == 302

	saved_name = os.listdir(file.getGroupFolder('testing'))[0]
	test_file = os.path.join(file.getGroupFolder('testing'), saved_name)
	mtime = os.stat(test_file).st_mtime

	response = client.get('/filelist/testing')
	assert response.status_code == 200

	assert response.get_json() == [{
	    'filename': saved_name,
	    'date': mtime * 1000,
	    'size': 14,
	}]
