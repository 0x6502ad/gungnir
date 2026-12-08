# libraries
from flask import Blueprint, request, current_app, redirect
from werkzeug.utils import secure_filename
import os

# gungnir modules
from src.updateCache import updateCache

#functions for changing to unique filename
def decimalTo64mal(num):
  # in the order of ascii
  numberMap = (
      '0123456789'
      + '.'
      + 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
      + '_'
      + 'abcdefghijklmnopqrstuvwxyz'
  )

  # 64 is the lenght of the array. it can be 63, 31, 69
  string = ''
  while num != 0:
    string = numberMap[num % 64] + string
    num = num // 64

  return string

def unique_filename(filepath, filename):
	stats=os.stat(filepath)
	ms=int(stats.st_mtime * 1000)
	converted_ms=decimalTo64mal(ms)

	name,ext=os.path.splitext(filename)
	return f'{name}_{converted_ms}{ext}'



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

	tmp_filepath = os.path.join(folder, f'.tmp_{filename}')  #creating temporary filename for replacing

	if file:
		file.save(tmp_filepath)
		
		filename_new=unique_filename(tmp_filepath, filename)
		
		filepath=os.path.join(folder,filename_new)
		
		os.rename(tmp_filepath, filepath)
		
		updateCache(current_app)
		return redirect('/')
