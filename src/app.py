import os
from flask import Flask, flash, redirect, request, url_for, jsonify, send_from_directory
from werkzeug.utils import secure_filename
from datetime import datetime

UPLOAD_FOLDER = 'files/'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def index():
	return '''
	<!doctype html>
	<title>Upload new File</title>
	<h1>Upload new File</h1>
	<form action="/upload" method=post enctype=multipart/form-data>
		<input type=file name=file required>
		<input type=submit value=Upload>
	</form>
	<h2>Uploaded Files</h2>
    <ul id="list"></ul>
	<script>
	fetch('/filelist')
    .then(response => response.json())
    .then(files => {
        const list = document.getElementById('list');
        for (const name of files) {
            const file = document.createElement('li');

            const link = document.createElement('a');
            link.href = '/download/' + name.filename;
            link.textContent = name.filename;
            file.append(link);

            list.append(file);
        }
    });
	</script>
	'''

@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
	if request.method == 'POST':
		# check if the post request has the file part
		if 'file' not in request.files:
			flash('No file part')
			return redirect('/')
		file = request.files['file']
		# If the user does not select a file, the browser submits an
		# empty file without a filename.
		if file.filename == '':
			flash('No selected file')
			return redirect('/')
		if file:
			filename = secure_filename(file.filename)
			file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
			return redirect('/')


@app.route('/filelist')
def displayFile():
	folder=app.config['UPLOAD_FOLDER']
	entries=[]

	for filename in os.listdir(folder):
		filepath=os.path.join(folder, filename)
		if os.path.isfile(filepath):
			stats=os.stat(filepath)      #get file metadata 
			
			upload_time=datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M')

			entries.append({
			    'filename':filename,
			    'upload_time':upload_time,
			    'size_bytes':stats.st_size,
			    'size_kb':round(stats.st_size/1024, 2)
			});
			#still not a single dragon in sight 
	return jsonify(entries)

@app.route('/download/<filename>')
def download_file(filename):
	return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=5000)

