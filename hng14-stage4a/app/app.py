from flask import Flask, jsonify, request
import os
import time
import random

app = Flask(__name__)

MODE = os.getenv("MODE", "stable")
VERSION = os.getenv("APP_VERSION", "v1")
START_TIME = time.time()

chaos_state = {
    "slow": False,
    "duration": 0,
    "error": False,
    "rate": 0
}

@app.after_request
def add_headers(response):
    if MODE == "canary":
        response.headers["X-Mode"] = "canary"
    return response

@app.route("/")
def home():
    if chaos_state["slow"]:
        time.sleep(chaos_state["duration"])

    if chaos_state["error"]:
        if random.random() < chaos_state["rate"]:
            return jsonify({"error": "simulated failure"}), 500

    return jsonify({
        "message": "Welcome to SwiftDeploy",
        "mode": MODE,
        "version": VERSION,
        "timestamp": time.time()
    })

@app.route("/healthz")
def healthz():
    uptime = int(time.time() - START_TIME)
    return jsonify({
        "status": "ok",
        "uptime": uptime
    })

@app.route("/chaos", methods=["POST"])
def chaos():
    if MODE != "canary":
        return jsonify({"error": "chaos only enabled in canary"}), 403

    data = request.json

    if data["mode"] == "slow":
        chaos_state["slow"] = True
        chaos_state["duration"] = data["duration"]

    elif data["mode"] == "error":
        chaos_state["error"] = True
        chaos_state["rate"] = data["rate"]

    elif data["mode"] == "recover":
        chaos_state["slow"] = False
        chaos_state["error"] = False
        chaos_state["duration"] = 0
        chaos_state["rate"] = 0

    return jsonify({"status": "updated"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("APP_PORT", 3000)))
