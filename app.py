from flask import Flask, jsonify
from services.github_service import fetch_user_gists

app = Flask(__name__)

@app.route('/<username>', methods=['GET'])
def get_gists(username):
    data, status_code = fetch_user_gists(username)
    return jsonify(data), status_code


@app.errorhandler(Exception)
def handle_exception(e):
    return jsonify({
        "error": "Unhandled exception",
        "details": str(e)
    }), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)