import os
from flask import Flask, flash, redirect, request, url_for, jsonify, send_from_directory
from werkzeug.utils import secure_filename
from datetime import datetime
import json


app = Flask(__name__)

UPLOAD_FOLDER = os.path.join(app.instance_path, 'files/')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


CACHE_FOLDER = os.path.join(app.instance_path, 'cache/')
os.makedirs(CACHE_FOLDER, exist_ok=True)
app.config['CACHE_FOLDER'] = CACHE_FOLDER

with open(os.path.join(app.config['CACHE_FOLDER'], 'filelist.json'), 'w') as f:
	f.write('[]\n');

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
			updateCache();
			return redirect('/')


@app.route('/filelist')
def displayFile():
	# in here filelist json can be absent and return 404.
	return send_from_directory(app.config["CACHE_FOLDER"], 'filelist.json')

def updateCache():
	folder=app.config['UPLOAD_FOLDER']
	entries=[]

	for filename in os.listdir(folder):
		filepath=os.path.join(folder, filename)
		if os.path.isfile(filepath):
			stats=os.stat(filepath)      #get file metadata 
			
			entries.append({
			    'filename':filename,
			    'date':stats.st_mtime,
			    'size':stats.st_size
			});

	with open(os.path.join(app.config['CACHE_FOLDER'], 'filelist.json') , 'w') as f:
		json.dump(entries, f)

@app.route('/download/<filename>')
def download_file(filename):
	return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=5000)

