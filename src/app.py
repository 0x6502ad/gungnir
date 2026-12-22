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


CACHE_FOLDER = os.path.join(app.instance_path, 'cache/')
os.makedirs(CACHE_FOLDER, exist_ok=True)


app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['CACHE_FOLDER'] = CACHE_FOLDER


@app.route('/')
def index():
#	return "Service Unavailable", 503;
	return send_from_directory(app.root_path, 'index.html');


@app.route('/filelist/<groupname>')
def displayFile(groupname):
	# in here filelist json can be absent and return 404.
	# this case is handled in if __name__. However when testing, that
	# line does not run

	# TODO. implement getCacheFolder in cacheObject singleton
	folder = Cache().getCacheFolder();
	return send_from_directory(folder, File().secName(groupname + '.json'))


@app.route('/download/<groupname>/<filename>')
def download_file(groupname, filename):
	# TODO. implement getGroupFolder in fileObject singleton
	folder = File().getGroupFolder(groupname);
	return send_from_directory(folder, filename);

@app.route('/grouplist')
def groupList():
	folder=Cache().getCacheFolder();
	return send_from_directory(folder, 'grouplist.json')

@app.route('/makeGroup/<groupname>')
def makeGroup(groupname):
	Cache().appendGroup(File().secName(groupname));
	return "<h1>Group is added<h1>"

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

if __name__ == "__main__":
	cache = Cache();
	cache.setUpload(app.config['UPLOAD_FOLDER']);
	cache.setCache(app.config['CACHE_FOLDER']);
	cache.appendGroup('general');
	cache.updateCache('general');
	
	file = File();
	file.setUpload(app.config['UPLOAD_FOLDER']);

	app.run(host="0.0.0.0", port=5000)

