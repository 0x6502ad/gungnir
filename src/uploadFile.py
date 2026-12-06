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
		flash('No file part')
		return redirect('/')

	file = request.files['file']

	# select file is required, but just in case
	if file.filename == '':
		flash('No selected file')
		return redirect('/')

	if file:
		filename = secure_filename(file.filename)
		folder = current_app.config['UPLOAD_FOLDER'];

		file.save(os.path.join(folder, filename))

		updateCache(current_app);

		return redirect('/')
