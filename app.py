import json
import subprocess
from pathlib import Path
from flask import Flask, render_template, jsonify, request

PHOTO_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif",
    ".heic", ".heif", ".webp", ".raw", ".cr2", ".cr3", ".nef",
    ".nrw", ".arw", ".raf", ".orf", ".rw2", ".dng", ".psd",
    ".avif", ".jxl",
}

app = Flask(__name__)

DATA_FILE = Path(__file__).parent / "scan_result.json"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/tree")
def api_tree():
    if not DATA_FILE.exists():
        return jsonify({"error": "Fichier scan_result.json introuvable. Lancez scan.py d'abord."}), 404
    with open(DATA_FILE, encoding="utf-8") as f:
        data = json.load(f)
    return jsonify(data)


@app.route("/api/open_folder", methods=["POST"])
def open_folder():
    path = request.json.get("path", "")
    if not path or not Path(path).is_dir():
        return jsonify({"error": "Chemin invalide"}), 400
    try:
        subprocess.Popen(["explorer", path])
        return jsonify({"ok": True})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/photos")
def api_photos():
    path = request.args.get("path", "")
    if not path or not Path(path).is_dir():
        return jsonify({"error": "Chemin invalide"}), 400
    try:
        photos = sorted(
            f.name for f in Path(path).iterdir()
            if f.is_file() and f.suffix.lower() in PHOTO_EXTENSIONS
        )
    except OSError as e:
        return jsonify({"error": str(e)}), 500
    return jsonify({"path": path, "photos": photos})


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5000)
