import os
import json

class Cache:
	upload = None;
	cache  = None;

	_instance = None
	var = 1;

	def __new__(cls, *args, **kwargs):
		if cls._instance is None:
			cls._instance = super().__new__(cls)
		return cls._instance

	def setUpload(self, upload):
		self.upload = upload;

	def setCache(self, cache):
		self.cache  = cache;

	def updateCache(self, group):
		entries = [];

		folder = os.path.join(self.upload, group);
		os.makedirs(folder, exist_ok=True)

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
		os.makedirs(self.cache, exist_ok=True)
		filepath=os.path.join(self.cache, 'grouplist.json')
		groups=[]

		if os.path.isfile(filepath):
			with open(filepath, 'r') as f:
				groups=json.load(f)

		if not any(g.get('name')==group for g in groups):  #preventing dublicates in appendGroup
			if group=='general':
				groups.insert(0, {'name': group})
			else:
				groups.append({'name': group})
			with open(filepath, 'w') as f:
				json.dump(groups, f)