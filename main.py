import os

from flask import Flask, request, send_file, send_from_directory

app = Flask(__name__)

@app.route("/")
def index():
    return send_file('src/index.html')

@app.route('/favicon.ico')
def favicon():
    return send_from_directory(os.path.join(app.root_path, 'src'),
                               'favicon.ico', mimetype='image/vnd.microsoft.icon')

@app.route("/detect", methods=['POST'])
def detect():
    data = request.json
    print(f"Received payload: {data}")
    return "Payload received"

def main():
    app.run(host="0.0.0.0", port=5000, debug=True)

if __name__ == "__main__":
    main()
