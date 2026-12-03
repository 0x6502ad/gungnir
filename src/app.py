import os
from flask import Flask, Response, flash, redirect, request, url_for
from werkzeug.utils import secure_filename
from datetime import datetime

UPLOAD_FOLDER = 'files/'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def upload_file():
	if request.method == 'POST':
		# check if the post request has the file part
		if 'file' not in request.files:
			flash('No file part')
			return redirect('/')
		file = request.files['file']
		# If the user does not select a file, the browser submits an
		# empty file without a filename.
		if file.filename == '':
			flash('No selected file')
			return redirect('/')
		if file:
			filename = secure_filename(file.filename)
			file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
			return redirect('/')
	return '''
	<!doctype html>
	<title>Upload new File</title>
	<h1>Upload new File</h1>
	<form method=post enctype=multipart/form-data>
	  <input type=file name=file required>
	  <input type=submit value=Upload>
	</form>
	'''


@app.route('/filelist')
def displayFile():
  folder=app.config['UPLOAD_FOLDER']
  entries=[]

  for filename in os.listdir(folder):
    filepath=os.path.join(folder, filename)
    if os.path.isfile(filepath):
      stats=os.stat(filepath)      #get file metadata 
      
      upload_time=datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M')
      size_kb=stats.st_size/1024
      
      entries.append(f'{filename} | {upload_time} | {size_kb:.2f} KB')

  if not entries:
    return Response('No files uploaded yet.',mimetype='text/plain')

  
  return Response('\n'.join(entries), mimetype='text/plain')               #no dragons anymore

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=5000)

