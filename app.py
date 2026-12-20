from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api', methods=['GET'])
def api():
    return jsonify({"message": "Hello World", "status": "success"})

if __name__ == '__main__':
    app.run(port=5000, debug=True)