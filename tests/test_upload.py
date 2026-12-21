import sys
import os
import io

# Add the app root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

# Now we can import the 'app' object from our source code
from src.app import app
from src.fileObject import File
from src.cacheObject import Cache


def test_upload_post(tmp_path):
	file = File();
	cache = Cache();

	file.setUpload(os.path.join(str(tmp_path), 'files/'));
	cache.setCache(os.path.join(str(tmp_path), 'cache/'));
	cache.setUpload(os.path.join(str(tmp_path), 'files/'));

	app.config["SECRET_KEY"] = "test-secret"

	client = app.test_client()

	response = client.post(
	    "/upload/general",
	    data={"file": (io.BytesIO(b"i use arch btw"), "test.txt")},
	    content_type="multipart/form-data")

	assert response.status_code == 302

	uploaded_files = os.listdir(file.getGroupFolder('general'))

	assert len(uploaded_files) == 1
	assert uploaded_files[0].startswith('test-') and uploaded_files[0].endswith('.txt')
	
	assert (open(os.path.join(file.getGroupFolder('general'), 
	    uploaded_files[0]), 'rb').read()== b'i use arch btw');
