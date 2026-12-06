# libraries
from flask import Blueprint, request, current_app, redirect
from werkzeug.utils import secure_filename
import os

# gungnir modules
from src.updateCache import updateCache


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

	filename = secure_filename(file.filename)
	folder = current_app.config['UPLOAD_FOLDER'];

	filepath = os.path.join(folder, filename);

	if os.path.isfile(filepath):
		return "<h1>This file name exists<h1>";

	if file:
		file.save(filepath)

		updateCache(current_app);

		return redirect('/')
