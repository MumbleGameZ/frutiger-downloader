import os
import glob
from flask import Flask, render_template, request, send_file
import yt_dlp

app = Flask(__name__, template_folder='.', static_folder='.')

DOWNLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'downloads')
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download():
    url = request.form.get('url')
    
    ydl_opts = {
        'format': 'best',
        'outtmpl': os.path.join(DOWNLOAD_FOLDER, '%(title)s.%(ext)s'),
        'extractor_args': {'youtube': {'player_client': ['android', 'ios']}},
        'quiet': True
    }
    
    # Clean up old temporary files
    for f in glob.glob(os.path.join(DOWNLOAD_FOLDER, '*')):
        try: os.remove(f)
        except Exception: pass

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)

    return send_file(
        filename,
        as_attachment=True,
        download_name=os.path.basename(filename)
    )

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)