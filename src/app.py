import os
from datetime import datetime
from flask import Flask, flash, request, redirect, url_for, send_from_directory, render_template_string
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'files/'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.secret_key = 'super_secret_key_change_me'  # Required for flash() messages

def format_size(size_bytes):
    """Convert bytes into a human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} PB"

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file part')
            return redirect('/')
        file = request.files['file']
        if file.filename == '':
            flash('No selected file')
            return redirect('/')
        if file:
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            return redirect('/')

    uploaded_files = []
    for filename in os.listdir(app.config['UPLOAD_FOLDER']):
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if os.path.isfile(filepath):
            stats = os.stat(filepath)
            uploaded_files.append({
                'name': filename,
                'size': format_size(stats.st_size),
                'raw_time': stats.st_mtime,
                'upload_time': datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
            })

    uploaded_files.sort(key=lambda x: x['raw_time'], reverse=True)

    return render_template_string('''
    <!doctype html>
    <html>
    <head>
        <title>File Share</title>
        <style>
            body { font-family: sans-serif; max-width: 750px; margin: 40px auto; padding: 0 20px; }
            table { width: 100%; border-collapse: collapse; margin-top: 25px; }
            th, td { padding: 10px; border-bottom: 1px solid #ddd; text-align: left; }
            th { background-color: #f4f4f4; }
            a { color: #0066cc; text-decoration: none; font-weight: bold; }
            a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <h1>Upload new File</h1>
        <form method="post" enctype="multipart/form-data">
            <input type="file" name="file" required>
            <input type="submit" value="Upload">
        </form>

        <h2>Available Files</h2>
        {% if files %}
        <table>
            <tr>
                <th>File Name (Click to Download)</th>
                <th>Size</th>
                <th>Uploaded At</th>
            </tr>
            {% for file in files %}
            <tr>
                <td><a href="{{ url_for('download_file', filename=file.name) }}">{{ file.name }}</a></td>
                <td>{{ file.size }}</td>
                <td>{{ file.upload_time }}</td>
            </tr>
            {% endfor %}
        </table>
        {% else %}
        <p>No files uploaded yet.</p>
        {% endif %}
    </body>
    </html>
    ''', files=uploaded_files)

@app.route('/download/<path:filename>')
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)