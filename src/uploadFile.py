# libraries
from flask import Blueprint, request, redirect ,session
import os
import time

# gungnir modules
from src.cacheObject import Cache
from src.fileObject import File
from werkzeug.utils import secure_filename

uploadPage = Blueprint('uploadPage', __name__)

@uploadPage.route('/upload', methods=['GET'])
@uploadPage.route('/<group>/upload', methods=['GET'])
def whyAreYouHere(group='general'):
	return "It is such a shame to come here empty handed"

@uploadPage.route('/upload', methods=['POST'])
@uploadPage.route('/<group>/upload', methods=['POST'])

def uploadFile(group='general'):
	group=secure_filename(group)

	if group!='general' and group not in session.get('unlocked_groups', []):
		return 'Unauthorized', 403

	# check if the post request has the file part
	if 'file' not in request.files:
		return '<h1>No file part</h1>'

	file = request.files['file']

	# select file is required, but just in case
	if file.filename == '':
		return "<h1>No selected file</h1>";

	if file:                               #saving and updateing based on group instead of 'general'
		fileObject = File();
		fileObject.saveFile(file, group);
		
		cache = Cache();
		cache.updateCache(group);
		
		return redirect('/' if group == 'general' else f'/{group}')
