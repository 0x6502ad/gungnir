import sys
import os

# Add the 'src' directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

# Now we can import the 'app' object from our source code
from app import app
import io


def test_upload_post(tmp_path):
	app.config["UPLOAD_FOLDER"] = str(tmp_path)
	app.config["SECRET_KEY"] = "test-secret"
	client = app.test_client()

	response = client.post(
	    "/",
	    data={"file": (io.BytesIO(b"i use arch btw"), "test.txt")},
	    content_type="multipart/form-data",
	)

	assert response.status_code == 302
	assert (tmp_path / "test.txt").read_bytes() == b"i use arch btw"

def test_filelist_route():
	client = app.test_client()
	response = client.get('/filelist')

	assert response.status_code == 200
	assert response.data == b'here be dragons'

def test_download_file(tmp_path):
	app.config["UPLOAD_FOLDER"] = str(tmp_path)
	app.config["SECRET_KEY"] = "test-secret"
	client = app.test_client()

	response = client.post(
	    "/",
	    data={"file": (io.BytesIO(b"i use arch btw"), "test.txt")},
	    content_type="multipart/form-data",
	)

	response2 = client.get('/download/test.txt');

	assert response.status_code == 302
	assert (tmp_path / "test.txt").read_bytes() == response2.data;
