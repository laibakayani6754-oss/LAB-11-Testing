
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/register', methods=['POST'])
def register():

    data = request.get_json()

    credits = data['credits']
    final_semester = data['final_semester']
    advisor_approval = data['advisor_approval']

    if credits >= 12 and credits <= 18:
        return jsonify({
            "message": "Registration successful"
        })

    elif credits < 12 and final_semester and advisor_approval:
        return jsonify({
            "message": "Registration successful"
        })

    else:
        return jsonify({
            "message": "Registration rejected"
        })
