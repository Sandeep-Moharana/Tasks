from flask import Flask, request, jsonify, render_template
import os
from compress import sequential_compress, direct_compress, get_size

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
COMPRESSED_FOLDER = "static/compressed"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(COMPRESSED_FOLDER, exist_ok=True)

@app.route("/compress_seq", methods=["POST"])
def compress_seq():
    file = request.files["audio"]

    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    output_path = os.path.join(COMPRESSED_FOLDER, "seq_" + file.filename + ".mp3")

    file.save(input_path)

    sequential_compress(input_path, output_path)

    return jsonify({
        "type": "sequential",
        "file": output_path,
        "size_kb": get_size(output_path)
    })


@app.route("/compress_direct", methods=["POST"])
def compress_direct_route():
    file = request.files["audio"]

    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    output_path = os.path.join(COMPRESSED_FOLDER, "direct_" + file.filename + ".mp3")

    file.save(input_path)

    direct_compress(input_path, output_path)

    return jsonify({"type": "direct", "file": output_path})

if __name__ == "__main__":
    app.run(debug=True)