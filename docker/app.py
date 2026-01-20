import os
import signal
import sys
import socket
from datetime import datetime
from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "unknown")
PORT = int(os.getenv("PORT", "8080"))

shutdown_requested = False

@app.route("/health", methods=["GET"])
def health():
    return jsonify(status="ok"), 200

@app.route("/info", methods=["GET"])
def info():
    return jsonify(
        version=APP_VERSION,
        hostname=socket.gethostname(),
        timestamp=datetime.utcnow().isoformat() + "Z"
    ), 200

def shutdown_handler(signum, frame):
    global shutdown_requested
    if not shutdown_requested:
        shutdown_requested = True
        print("Shutdown signal received. Shutting down gracefully...")
        sys.exit(0)

signal.signal(signal.SIGTERM, shutdown_handler)
signal.signal(signal.SIGINT, shutdown_handler)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
