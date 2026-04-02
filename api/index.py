from flask import Flask, request, jsonify
from flask_cors import CORS
import yt_dlp

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Sami Downloader API is Running!"

@app.route('/get_link')
def get_link():
    url = request.args.get('url')
    if not url:
        return jsonify({"status": "error", "message": "URL missing"}), 400

    ydl_opts = {
        'format': 'best',
        'quiet': True,
        'noplaylist': True,
        'nocheckcertificate': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return jsonify({
                "status": "success",
                "title": info.get('title'),
                "download_url": info.get('url'),
                "thumbnail": info.get('thumbnail')
            })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# Vercel ko ye line chahiye hoti hai
app.debug = True