import sys
import os
from datetime import datetime
import html5lib
import io
import json

# Add the 'src' directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

# Now we can import the 'app' object from our source code
from app import app


def test_upload_post(tmp_path):
	app.config["UPLOAD_FOLDER"] = str(tmp_path)
	app.config["SECRET_KEY"] = "test-secret"
	client = app.test_client()

	response = client.post(
	    "/upload",
	    data={"file": (io.BytesIO(b"i use arch btw"), "test.txt")},
	    content_type="multipart/form-data"
	)

	assert response.status_code == 302
	assert (tmp_path / "test.txt").read_bytes() == b"i use arch btw"

def test_filelist_route(tmp_path):
  upload_dir = tmp_path / 'files'
  upload_dir.mkdir()
  manifest_file = tmp_path / 'jsonfiles' / 'filelist.json'

  app.config['UPLOAD_FOLDER'] = str(upload_dir)
  app.config['MANIFEST_PATH'] = str(manifest_file)
  client = app.test_client()

  response = client.get('/filelist')
  assert response.status_code == 200
  assert response.get_json() == []
  assert json.loads(manifest_file.read_text(encoding='utf-8')) == []

  test_file = upload_dir / 'test.txt'
  test_file.write_bytes(b'i use arch btw')

  mtime = os.stat(test_file).st_mtime
  upload_time = datetime.fromtimestamp(mtime)
  expected_ms = int(upload_time.timestamp() * 1000)
  expected_time = upload_time.strftime('%Y-%m-%d %H:%M')

  response = client.get('/filelist')
  expected = [{
      'filename': 'test.txt',
      'upload_time(ms)': expected_ms,
      'upload_time(date_time)': expected_time,
      'size_bytes': 14,
      'size_kb': 0.01,}]
  
  assert response.status_code == 200
  assert response.get_json() == expected
  assert json.loads(manifest_file.read_text(encoding='utf-8')) == expected

def test_download_file(tmp_path):
	app.config["UPLOAD_FOLDER"] = str(tmp_path)
	app.config["SECRET_KEY"] = "test-secret"
	client = app.test_client()

	response = client.post(
	    "/upload",
	    data={"file": (io.BytesIO(b"i use arch btw"), "test.txt")},
	    content_type="multipart/form-data",
	)

	response2 = client.get('/download/test.txt');

	assert response.status_code == 302
	assert (tmp_path / "test.txt").read_bytes() == response2.data;

def test_html_has_no_errors():
    html = app.test_client().get("/").get_data(as_text=True)

    parser = html5lib.HTMLParser(strict=True)
    parser.parse(html)   # raises ParseError if the HTML is broken