import os
from flask import Flask, flash, redirect, request, url_for, jsonify, send_from_directory
from werkzeug.utils import secure_filename
from datetime import datetime
import json


app = Flask(__name__)

UPLOAD_FOLDER = os.path.join(app.instance_path, 'files/')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


MANIFEST_DIR = os.path.join(app.instance_path, 'jsonfiles')
os.makedirs(MANIFEST_DIR, exist_ok=True)                                        #outside from upload_files
app.config['MANIFEST_PATH']=os.path.join(MANIFEST_DIR, 'filelist.json')

@app.route('/')
def index():
	return send_from_directory(app.root_path, 'index.html');

@app.route('/upload', methods=['POST'])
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
			
			upload_time=datetime.fromtimestamp(stats.st_mtime)
			ms=int(upload_time.timestamp()*1000)
			formatted_ms = upload_time.strftime("%Y-%m-%d %H:%M")


			entries.append({
			    'filename':filename,
			    'upload_time(ms)':ms,
			    'upload_time(date_time)':formatted_ms,
			    'size_bytes':stats.st_size,
			    'size_kb':round(stats.st_size/1024, 2)
			});

		os.makedirs(os.path.dirname(app.config['MANIFEST_PATH']), exist_ok=True)
		with open(app.config['MANIFEST_PATH'], 'w', encoding='utf-8') as f:
			json.dump(entries, f, indent=4)
	return jsonify(entries)

@app.route('/download/<filename>')
def download_file(filename):
	return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=5000)

