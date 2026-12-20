import os
import json

class Cache:
	app    = None;
	upload = None;
	cache  = None;

	_instance = None
	var = 1;

	def __new__(cls, *args, **kwargs):
		if cls._instance is None:
			cls._instance = super().__new__(cls)
		return cls._instance

	def setApp(self, app):
		self.app = app;
		self.upload = app.config['UPLOAD_FOLDER'];
		self.cache  = app.config['CACHE_FOLDER'];

	def updateCache(self, group):
		entries = [];

		folder = os.path.join(self.upload, group);

		for filename in os.listdir(folder):
			filepath=os.path.join(folder, filename)

			if os.path.isfile(filepath):
				#get file metadata
				stats=os.stat(filepath)

				# file name, date in unix millis, file size
				entries.append({
				    'filename':filename,
				    'date':(stats.st_mtime * 1000),
				    'size':stats.st_size
				});

			# there used to be comment in here.

		with open(os.path.join(self.cache, f'{group}.json') , 'w') as f:
			json.dump(entries, f)    #now supports groups

	def getCacheFolder(self):    #saving group's cache in its json file , not in filelist
		return self.cache

	def appendGroup(self, group):
		filepath=os.path.join(self.cache, 'grouplist.json')
		groups=[]

		if os.path.isfile(filepath):
			with open(filepath, 'r') as f:
				groups=json.load(f)

		if not any(g.get('name')==group for g in groups):  #preventing dublicates in appendGroup
			groups.append({'name': group})
			with open(filepath, 'w') as f:
				json.dump(groups, f)

		with open(filepath, 'w') as f:
			json.dump(groups, f)
