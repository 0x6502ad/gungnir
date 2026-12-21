import sys
import os
import io

# Add the app root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

# Now we can import the 'app' object from our source code
from src.app import app
from src.fileObject import File
from src.cacheObject import Cache

def test_download_file(tmp_path):
	file = File();
	cache = Cache();

	file.setUpload(os.path.join(str(tmp_path), 'files/'));
	cache.setCache(os.path.join(str(tmp_path), 'cache/'));
	cache.setUpload(os.path.join(str(tmp_path), 'files/'));


	client = app.test_client()

	response = client.post(
	    "/upload/testing",
	    data={"file": (io.BytesIO(b"i use arch btw"), "test.txt")},
	    content_type="multipart/form-data",)

	saved_name = os.listdir(file.getGroupFolder('testing'))[0]
	response2 = client.get(f'/download/testing/{saved_name}')

	assert response.status_code == 302
	assert open(os.path.join(file.getGroupFolder('testing'), 
	    saved_name), 'rb').read() == response2.data
