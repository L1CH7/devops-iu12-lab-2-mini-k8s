import os
import socket
from flask import Flask, jsonify, Response

app: Flask = Flask(__name__)

@app.route('/', methods=["GET"])
def index() -> Response:
    """Returns service metadata including service name, hostname, and version.

    Returns:
        Response: A JSON response with service metadata.
    """
    return jsonify({
        "service": "devops-lab",
        "hostname": socket.gethostname(),
        "version": os.environ.get("APP_VERSION", "1.0.0"),
    })

@app.route('/health', methods=["GET"])
def health() -> Response:
    """Returns the health status of the application.

    Returns:
        Response: A JSON response containing status: ok.
    """
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
