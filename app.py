from flask import Flask, render_template, request, send_file, jsonify
from yt_dlp import YoutubeDL
from datetime import datetime
import os

app = Flask(__name__)

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/baixar", methods=["POST"])
def baixar():
    url = request.form.get("url")
    somente_audio = request.form.get("somente_audio") == "true"
    nome = request.form.get("nome") or datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    ext = "mp3" if somente_audio else "mp4"
    caminho = os.path.join(DOWNLOAD_DIR, f"{nome}.{ext}")

   opcoes = {
    "outtmpl": caminho,
    "noplaylist": True,
    "format": "bestvideo+bestaudio/best",
    "merge_output_format": "mp4",
    "cookiefile": "cookies.txt"
}


    if somente_audio:
        opcoes.update({
            "format": "bestaudio/best",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "320",
            }],
        })

    try:
        with YoutubeDL(opcoes) as ydl:
            ydl.download([url])
        return send_file(caminho, as_attachment=True)
    except Exception as e:
        return jsonify({"erro": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)

    