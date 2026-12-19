# libraries
import os
from flask import Flask, flash, redirect, request, url_for, jsonify, send_from_directory, render_template,session
import json


# gungnir modules
#from src.updateCache import updateCache
from src.uploadFile import uploadPage

from src.cacheObject import Cache
from src.fileObject import File

from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename


app = Flask(__name__)
app.register_blueprint(uploadPage);
app.secret_key=os.environ.get('SECRET_KEY', 'dev-secret-key-change-me')


UPLOAD_FOLDER = os.path.join(app.instance_path, 'files/')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

GENERAL_GROUP_FOLDER = os.path.join(UPLOAD_FOLDER, 'general/')
os.makedirs(GENERAL_GROUP_FOLDER, exist_ok=True)

CACHE_FOLDER = os.path.join(app.instance_path, 'cache/')
os.makedirs(CACHE_FOLDER, exist_ok=True)

GROUPS_FILE = os.path.join(app.instance_path, 'groups.json')


app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['CACHE_FOLDER'] = CACHE_FOLDER
app.config['GENERAL_GROUP_FOLDER'] = GENERAL_GROUP_FOLDER
app.config['GROUPS_FILE'] = GROUPS_FILE

def load_groups():
    if not os.path.isfile(app.config['GROUPS_FILE']):
        return {}
    with open(app.config['GROUPS_FILE'], 'r') as f:
    	return json.load(f)


def save_groups(groups):
	with open(app.config['GROUPS_FILE'], 'w') as f:
		json.dump(groups, f)



def is_authorized(group):
	if group == 'general':
		return True
	return group in session.get('unlocked_groups', [])

@app.route('/')
def index():
	return send_from_directory(app.root_path, 'index.html');


@app.route('/filelist')
def displayFile():
	# in here filelist json can be absent and return 404.
	# this case is handled in if __name__. However when testing, that
	# line does not run
	return send_from_directory(app.config["CACHE_FOLDER"], 'filelist.json')


@app.route('/download/<filename>')
def download_file(filename):
	return send_from_directory(app.config['GENERAL_GROUP_FOLDER'], filename)

@app.route('/groups/create', methods=['POST'])
def create_group():
  group = secure_filename(request.form.get('group', ''))
  password = request.form.get('password', '')

  if not group or group == 'general' or not password:
    return jsonify({'error': 'Valid group name and password required'}), 400

  groups = load_groups()
  if group in groups:
    return jsonify({'error': 'Group already exists'}), 409

  groups[group] = generate_password_hash(password)
  save_groups(groups)

  os.makedirs(os.path.join(app.config['UPLOAD_FOLDER'], group), exist_ok=True)
  Cache().updateCache(group)

  unlocked = session.get('unlocked_groups', [])
  unlocked.append(group)
  session['unlocked_groups'] = unlocked

  return redirect(f'/{group}')


@app.route('/<group>', methods=['GET', 'POST'])
def group_page(group):
  group = secure_filename(group)
  if group == 'general':
    return redirect('/')

  groups = load_groups()
  if group not in groups:
    return render_template('404.html'), 404

  if request.method == 'POST':
    password = request.form.get('password', '')
    if check_password_hash(groups[group], password):
      unlocked = session.get('unlocked_groups', [])
      if group not in unlocked:
        unlocked.append(group)
        session['unlocked_groups'] = unlocked
      return redirect(f'/{group}')
    return jsonify({'error': 'Invalid password'}), 401

  if not is_authorized(group):
    return jsonify({'error': 'Password required'}), 401

  return send_from_directory(app.root_path, 'index.html')


@app.route('/<group>/filelist')
def group_filelist(group):
  group = secure_filename(group)
  if group == 'general':
    return redirect('/filelist')

  if not is_authorized(group):
    return jsonify({'error': 'Unauthorized'}), 403

  return send_from_directory(
      app.config['CACHE_FOLDER'], f'{group}_filelist.json'
  )


@app.route('/<group>/download/<filename>')
def group_download(group, filename):
  group = secure_filename(group)
  if group == 'general':
    return redirect(f'/download/{filename}')

  if not is_authorized(group):
    return jsonify({'error': 'Unauthorized'}), 403

  group_folder = os.path.join(app.config['UPLOAD_FOLDER'], group)
  return send_from_directory(group_folder, filename)


@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

if __name__ == "__main__":
	cache = Cache();
	cache.setApp(app);
	cache.updateCache('general');
	
	File().setApp(app);
	app.run(host="0.0.0.0", port=5000)

