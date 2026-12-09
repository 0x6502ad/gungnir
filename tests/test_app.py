import sys
import os
import time
import html5lib
import io
import json

# Add the app root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

# Now we can import the 'app' object from our source code
from src.app import app
from src.uploadFile import decimalTo64mal, unique_filename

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
	    content_type="multipart/form-data")

	assert response.status_code == 302

	uploaded_files = os.listdir(file_dir)

	assert len(uploaded_files) == 1
	assert uploaded_files[0].startswith('test-') and uploaded_files[0].endswith('.txt')
	
	assert (open(os.path.join(file_dir, uploaded_files[0]), 'rb').read()== b'i use arch btw')

	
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
	    content_type="multipart/form-data")
	assert response.status_code == 302

	saved_name = os.listdir(file_dir)[0]
	test_file = os.path.join(file_dir, saved_name)
	mtime = os.stat(test_file).st_mtime

	response = client.get('/filelist')
	assert response.status_code == 200

	assert response.get_json() == [{
	    'filename': saved_name,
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
	    content_type="multipart/form-data",)

	saved_name = os.listdir(file_dir)[0]
	response2 = client.get(f'/download/{saved_name}')

	assert response.status_code == 302
	assert open(os.path.join(file_dir, saved_name), 'rb').read() == response2.data

	
def test_html_has_no_errors():
    html = app.test_client().get("/").get_data(as_text=True)

    parser = html5lib.HTMLParser(strict=True)
    parser.parse(html)   # raises ParseError if the HTML is broken


def test_decimal_to_64mal():
	assert decimalTo64mal(1) == '1'
	assert decimalTo64mal(37) == '_'
	assert decimalTo64mal(63) == 'z'
	assert decimalTo64mal(1796540529) == '1f5FWl'


def test_unique_filename(monkeypatch):
	monkeypatch.setattr(time, 'time', lambda: 1796540.529)
	expected_encoded = decimalTo64mal(1796540529)

	assert unique_filename('test.txt') == f'test-{expected_encoded}.txt'