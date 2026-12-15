# libraries
from flask import Blueprint, request, redirect
import os
import time

# gungnir modules
#from src.updateCache import updateCache
from src.cacheObject import Cache
from src.fileObject import File

#functions for changing to unique filename


uploadPage = Blueprint('uploadPage', __name__)

@uploadPage.route('/upload', methods=['GET'])
def whyAreYouHere():
	return "It is such a shame to come here empty handed"

@uploadPage.route('/upload', methods=['POST'])
def uploadFile():
	# check if the post request has the file part
	if 'file' not in request.files:
		return '<h1>No file part</h1>'

	file = request.files['file']

	# select file is required, but just in case
	if file.filename == '':
		return "<h1>No selected file</h1>";

	if file:
		fileObject = File();
		fileObject.saveFile(file);
		
		cache = Cache();
		cache.updateCache();
		
		return redirect('/')
