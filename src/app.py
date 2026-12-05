import os
from flask import Flask, flash, redirect, request, url_for, jsonify, send_from_directory
from werkzeug.utils import secure_filename
import json


app = Flask(__name__)

UPLOAD_FOLDER = os.path.join(app.instance_path, 'files/')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

CACHE_FOLDER = os.path.join(app.instance_path, 'cache/')
os.makedirs(CACHE_FOLDER, exist_ok=True)


app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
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

		# select file is required, but just in case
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
	# this case is handled above index route but, when testing that line 
	# does not affect tmp folder
	return send_from_directory(app.config["CACHE_FOLDER"], 'filelist.json')

def updateCache():
	folder=app.config['UPLOAD_FOLDER']
	entries=[]

	for filename in os.listdir(folder):
		filepath=os.path.join(folder, filename)
		if os.path.isfile(filepath):
			stats=os.stat(filepath)    #get file metadata 

			# i have learned that it is spelled millis not millies
			# my whole life was a lie
			entries.append({
			    'filename':filename,
			    'date':stats.st_mtime, # file date in unix millis
			    'size':stats.st_size # file size in bytes
			});
		# there used to be comment in here.

	with open(os.path.join(app.config['CACHE_FOLDER'], 'filelist.json') , 'w') as f:
		json.dump(entries, f)

@app.route('/download/<filename>')
def download_file(filename):
	return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=5000)

