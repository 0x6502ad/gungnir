import sys
import os
from datetime import datetime
import html5lib
import io
import json

# Add the app root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

# Now we can import the 'app' object from our source code
from src.app import app


def test_upload_post(tmp_path):
	file_dir = app.config['UPLOAD_FOLDER']= os.path.join(str(tmp_path), 'files/')
	cache_dir = app.config['CACHE_FOLDER']= os.path.join(str(tmp_path), 'cache/')
	app.config["SECRET_KEY"] = "test-secret"

	os.makedirs(cache_dir, exist_ok=True)
	os.makedirs(file_dir, exist_ok=True)

	client = app.test_client()

	response = client.post(
	    "/upload",
	    data={"file": (io.BytesIO(b"i use arch btw"), "test.txt")},
	    content_type="multipart/form-data"
	)

	assert response.status_code == 302
	assert (tmp_path / os.path.join(file_dir, "test.txt")).read_bytes() == b"i use arch btw"

def test_filelist_route(tmp_path):
	file_dir = app.config['UPLOAD_FOLDER']= os.path.join(str(tmp_path), 'files/')
	cache_dir = app.config['CACHE_FOLDER']= os.path.join(str(tmp_path), 'cache/')
	app.config["SECRET_KEY"] = "test-secret"

	os.makedirs(cache_dir, exist_ok=True)
	os.makedirs(file_dir, exist_ok=True)
	client=app.test_client()

	response=client.get('/filelist')
	assert response.status_code == 404

	response = client.post(
	    "/upload",
	    data={"file": (io.BytesIO(b"i use arch btw"), "test.txt")},
	    content_type="multipart/form-data"
	)
	assert response.status_code == 302

	test_file = os.path.join(file_dir, 'test.txt')

	mtime=os.stat(test_file).st_mtime

	response=client.get('/filelist')
	assert response.status_code==200

	assert response.get_json() == [{
	    'filename': 'test.txt',
	    'date': mtime * 1000,
	    'size': 14,
	}]

def test_download_file(tmp_path):
	file_dir = app.config['UPLOAD_FOLDER']= os.path.join(str(tmp_path), 'files/')
	cache_dir = app.config['CACHE_FOLDER']= os.path.join(str(tmp_path), 'cache/')
	app.config["SECRET_KEY"] = "test-secret"

	os.makedirs(cache_dir, exist_ok=True)
	os.makedirs(file_dir, exist_ok=True)

	client = app.test_client()

	response = client.post(
	    "/upload",
	    data={"file": (io.BytesIO(b"i use arch btw"), "test.txt")},
	    content_type="multipart/form-data",
	)

	response2 = client.get('/download/test.txt');

	assert response.status_code == 302
	assert (tmp_path / os.path.join(file_dir, "test.txt")).read_bytes() == response2.data;

def test_html_has_no_errors():
    html = app.test_client().get("/").get_data(as_text=True)

    parser = html5lib.HTMLParser(strict=True)
    parser.parse(html)   # raises ParseError if the HTML is broken