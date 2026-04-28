from flask import Flask, jsonify, request

app = Flask(__name__)

colleges = [
    {"id": 1, "name": "College A", "course": "BCA"},
    {"id": 2, "name": "College B", "course": "BBA"},
    {"id": 3, "name": "College C", "course": "BSC"}
]

@app.route('/')
def home():
    return "Working 🚀"

@app.route('/colleges')
def get_colleges():
    return jsonify(colleges)

if __name__ == '__main__':
    app.run(debug=True)