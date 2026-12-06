from flask import Blueprint, request, current_app, redirect
from werkzeug.utils import secure_filename
import os

from src.updateCache import updateCache

uploadPage = Blueprint('uploadPage', __name__)

@uploadPage.route('/upload', methods=['POST'])
def uploadFile():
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
			file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
			updateCache(current_app);
			return redirect('/')
