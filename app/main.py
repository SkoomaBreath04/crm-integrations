import os
from flask import Flask, jsonify
from dotenv import load_dotenv
load_dotenv()
app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify({"status": "ok", "version": "0.1.0"})

@app.route("/api/v1/sync/<platform>", methods=["POST"])
def trigger_sync(platform):
    supported = ["salesforce", "hubspot", "pipedrive"]
    if platform not in supported:
        return jsonify({"error": f"Unsupported platform: {platform}"}), 400
    return jsonify({"status": "queued", "platform": platform})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
