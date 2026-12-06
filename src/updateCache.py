import os
import json

def updateCache(app):
	folder=app.config['UPLOAD_FOLDER']
	cache_dir = app.config['CACHE_FOLDER'];
	entries=[]

	for filename in os.listdir(folder):
		filepath=os.path.join(folder, filename)
		if os.path.isfile(filepath):
			stats=os.stat(filepath)    #get file metadata 

			# i have learned that it is spelled millis not millies
			# my whole life was a lie
			entries.append({
			    'filename':filename,
			    'date':(stats.st_mtime * 1000), # file date in unix millis
			    'size':stats.st_size # file size in bytes
			});
		# there used to be comment in here.

	with open(os.path.join(cache_dir, 'filelist.json') , 'w') as f:
		json.dump(entries, f)
