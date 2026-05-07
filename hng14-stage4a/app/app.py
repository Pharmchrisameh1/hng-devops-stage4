from flask import Flask, jsonify, request
from prometheus_client import generate_latest

from metrics import *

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


@app.before_request
def before_request():

    request.start_time = time.time()


@app.after_request
def after_request(response):

    duration = time.time() - request.start_time

    http_requests_total.labels(
        request.method,
        request.path,
        response.status_code
    ).inc()

    http_request_duration_seconds.observe(duration)

    return response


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

            return jsonify({
                "error": "simulated failure"
            }), 500

    return jsonify({
        "message": "Welcome to SwiftDeploy",
        "mode": MODE,
        "version": VERSION,
        "timestamp": time.time()
    })


@app.route("/healthz")
def healthz():

    uptime = time.time() - START_TIME

    return jsonify({
        "status": "healthy",
        "uptime": uptime
    })


@app.route("/metrics")
def metrics():

    return generate_latest(), 200, {
        "Content-Type": "text/plain"
    }


@app.route("/chaos", methods=["POST"])
def chaos():

    if MODE != "canary":

        return jsonify({
            "error": "Chaos only enabled in canary mode"
        }), 403

    data = request.json

    mode = data.get("mode")

    if mode == "slow":

        chaos_state["slow"] = True

        chaos_state["duration"] = data.get(
            "duration",
            1
        )

        return jsonify({
            "message": "Slow chaos enabled"
        })

    elif mode == "error":

        chaos_state["error"] = True

        chaos_state["rate"] = data.get(
            "rate",
            0.5
        )

        return jsonify({
            "message": "Error chaos enabled"
        })

    elif mode == "recover":

        chaos_state["slow"] = False

        chaos_state["duration"] = 0

        chaos_state["error"] = False

        chaos_state["rate"] = 0

        return jsonify({
            "message": "Recovered"
        })

    return jsonify({
        "error": "Invalid chaos mode"
    }), 400


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=3000
    )
