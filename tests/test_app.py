import io
import os
import re
import sys
from datetime import datetime
import pytest

# Add the 'src' directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

# Now we can import the 'app' object from our source code
from app import app


@pytest.fixture
def client(tmp_path):
    app.config["TESTING"] = True
    app.config["UPLOAD_FOLDER"] = str(tmp_path)
    app.config["SECRET_KEY"] = "test-secret"
    with app.test_client() as client:
        yield client


def test_upload_post(client, tmp_path):
    response = client.post(
        "/",
        data={"file": (io.BytesIO(b"i use arch btw"), "test.txt")},
        content_type="multipart/form-data",
    )

    assert response.status_code == 302
    assert (tmp_path / "test.txt").read_bytes() == b"i use arch btw"


def test_empty_state(client):
    response = client.get("/")
    html = response.data.decode("utf-8")

    assert response.status_code == 200
    assert "No files uploaded yet." in html


def test_display_uploaded_files_with_size_and_time(client, tmp_path):
    # Create a test file with a known timestamp
    test_file = tmp_path / "arch_iso.txt"
    content = b"x" * 2048  # 2.0 KB
    test_file.write_bytes(content)

    fixed_timestamp = datetime(2026, 5, 10, 14, 30, 0).timestamp()
    os.utime(test_file, (fixed_timestamp, fixed_timestamp))

    response = client.get("/")
    html = response.data.decode("utf-8")

    assert response.status_code == 200
    assert "arch_iso.txt" in html
    assert "2.0 KB" in html
    assert "2026-05-10 14:30:00" in html
    assert 'href="/download/arch_iso.txt"' in html


def test_files_sorted_newest_first(client, tmp_path):
    old_file = tmp_path / "old.txt"
    new_file = tmp_path / "new.txt"
    old_file.write_bytes(b"old")
    new_file.write_bytes(b"new")

    os.utime(old_file, (1700000000, 1700000000))
    os.utime(new_file, (1800000000, 1800000000))

    response = client.get("/")
    html = response.data.decode("utf-8")

    assert html.index("new.txt") < html.index("old.txt")


def test_download_file(client, tmp_path):
    test_file = tmp_path / "notes.txt"
    test_file.write_bytes(b"secret arch notes")

    response = client.get("/download/notes.txt")

    assert response.status_code == 200
    assert response.data == b"secret arch notes"
    assert "attachment" in response.headers.get("Content-Disposition", "")