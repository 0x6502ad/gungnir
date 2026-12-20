# libraries
from flask import Blueprint, request, redirect
import os
import time

# gungnir modules
from src.cacheObject import Cache
from src.fileObject import File

uploadPage = Blueprint('uploadPage', __name__)

@uploadPage.route('/upload/<groupname>', methods=['GET'])
def whyAreYouHere(groupname):
	return "It is such a shame to come here empty handed"

@uploadPage.route('/upload/<groupname>', methods=['POST'])
@uploadPage.route('/upload/<groupname>/', methods=['POST'])

def uploadFile(groupname):
	# check if the post request has the file part
	if 'file' not in request.files:
		return '<h1>No file part</h1>'

	file = request.files['file']

	# select file is required, but just in case
	if file.filename == '':
		return "<h1>No selected file</h1>";

	if file:
		fileObject = File();
		groupname = fileObject.secName(groupname);

		fileObject.saveFile(file, groupname);
		
		cache=Cache()
		cache.appendGroup(groupname);
		cache.updateCache(groupname);
		
		return redirect('/')
