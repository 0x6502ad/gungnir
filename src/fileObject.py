# libraries
from werkzeug.utils import secure_filename
import os
import time

class File:
	app    = None;
	upload = None;

	_instance = None
	var = 1;

	def __new__(cls, *args, **kwargs):
		if cls._instance is None:
			cls._instance = super().__new__(cls)
		return cls._instance

	def setApp(self, app):
		self.app = app;
		self.upload = app.config['UPLOAD_FOLDER'];

	#functions for changing to unique filename
	def decimalTo64mal(self, num):
		# in the order of ascii
		numberMap = (
		    '0123456789' +
		    '.' +
		    'ABCDEFGHIJKLMNOPQRSTUVWXYZ' +
		    '_' +
		    'abcdefghijklmnopqrstuvwxyz'
		)

		# 64 is the lenght of the array. it can be 63, 31, 69
		string = ''
		while num != 0:
			string = numberMap[num % 64] + string
			num = num // 64

		return string

	def unique_filename(self, filename):
		
		ms=int(time.time()*1000)
		converted_ms=self.decimalTo64mal(ms)

		name,ext=os.path.splitext(filename)
		return f'{name}-{converted_ms}{ext}'

	def secName(self, name):
		return secure_filename(name)


	def getGroupFolder(self, group):
		return os.path.join(self.upload, self.secName(group))

	def saveFile(self, file, group):
		filename = secure_filename(file.filename)

		# second secure_filename is for just in case. if somehow
		# unique_filename can cause some problem
		filename = secure_filename(self.unique_filename(filename));
		group = secure_filename(group);

		group_folder = os.path.join(self.upload, group)
		os.makedirs(group_folder, exist_ok=True)

		filepath = os.path.join(self.upload, group, filename)

		if os.path.isfile(filepath):
			return;
		
		file.save(filepath);
