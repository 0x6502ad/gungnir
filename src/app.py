# libraries
import os
from flask import Flask, flash, redirect, request, url_for, jsonify, send_from_directory, render_template
import json


# gungnir modules
#from src.updateCache import updateCache
from src.uploadFile import uploadPage

from src.cacheObject import Cache
from src.fileObject import File


app = Flask(__name__)
app.register_blueprint(uploadPage);


UPLOAD_FOLDER = os.path.join(app.instance_path, 'files/')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

GENERAL_GROUP_FOLDER = os.path.join(UPLOAD_FOLDER, 'general/')
os.makedirs(GENERAL_GROUP_FOLDER, exist_ok=True)

CACHE_FOLDER = os.path.join(app.instance_path, 'cache/')
os.makedirs(CACHE_FOLDER, exist_ok=True)


app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['CACHE_FOLDER'] = CACHE_FOLDER
app.config['GENERAL_GROUP_FOLDER'] = GENERAL_GROUP_FOLDER


@app.route('/')
def index():
	return send_from_directory(app.root_path, 'index.html');


@app.route('/filelist')
def displayFile():
	# in here filelist json can be absent and return 404.
	# this case is handled in if __name__. However when testing, that
	# line does not run
	return send_from_directory(app.config["CACHE_FOLDER"], 'filelist.json')


@app.route('/download/<filename>')
def download_file(filename):
	return send_from_directory(app.config['GENERAL_GROUP_FOLDER'], filename)

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

if __name__ == "__main__":
	cache = Cache();
	cache.setApp(app);
	cache.updateCache('general');
	
	File().setApp(app);
	app.run(host="0.0.0.0", port=5000)

