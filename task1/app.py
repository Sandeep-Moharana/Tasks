from flask import Flask, request, jsonify, send_file, render_template
from PIL import Image
from collections import Counter
import heapq, io, json
import math

app = Flask(__name__)

def load_image(file):
    img = Image.open(file).convert('L')
    pixels = list(img.getdata())
    w, h = img.size
    arr = [pixels[i*w:(i+1)*w] for i in range(h)]
    return arr, w, h

def prediction(arr):
    h, w = len(arr), len(arr[0])
    res = [[0]*w for _ in range(h)]
    for i in range(h):
        for j in range(w):
            left = arr[i][j-1] if j > 0 else 0
            res[i][j] = arr[i][j] - left
    return res

def flatten(arr):
    return [x for row in arr for x in row]

def rle_encode(data):
    res = []
    prev, count = data[0], 1
    for x in data[1:]:
        if x == prev:
            count += 1
        else:
            res.append((prev, count))
            prev, count = x, 1
    res.append((prev, count))
    return res

def rle_flat(rle):
    out = []
    for v, c in rle:
        out.extend([v, c])
    return out

def huffman_build(freq):
    heap = [[wt, [sym, ""]] for sym, wt in freq.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        lo = heapq.heappop(heap)
        hi = heapq.heappop(heap)
        for p in lo[1:]: p[1] = '0' + p[1]
        for p in hi[1:]: p[1] = '1' + p[1]
        heapq.heappush(heap, [lo[0]+hi[0]] + lo[1:] + hi[1:])
    return dict(heap[0][1:])

def huffman_encode(data, codes):
    return ''.join(codes[x] for x in data)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/compress', methods=['POST'])
def compress():
    file = request.files['image']

    file_bytes = file.read()
    original_size = len(file_bytes)

    file.seek(0)

    arr, w, h = load_image(file)
    pred = prediction(arr)
    flat = flatten(pred)

    rle = rle_encode(flat)
    rle_data = rle_flat(rle)

    freq = Counter(rle_data)
    codes = huffman_build(freq)
    encoded = huffman_encode(rle_data, codes)

    bit_len = len(encoded)
    compressed_size = math.ceil(bit_len / 8)

    ratio = original_size / compressed_size if compressed_size != 0 else 0

    result = {
        "width": w,
        "height": h,
        "original_size": original_size,
        "compressed_size": compressed_size,
        "bitstream_length": bit_len,
        "compression_ratio": round(ratio, 2)
    }

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)