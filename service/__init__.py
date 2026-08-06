"""
Package: service
Package for the application models and service routes
This module creates and configures the Flask app and sets up the logging
and SQL database
"""
from flask import Flask
from flask_talisman import Talisman
from service import config
from flask_cors import CORS
...

app = Flask(__name__)
app.config.from_object(config)

talisman = Talisman(
    app,
    force_https=False,
    frame_options="SAMEORIGIN",
    content_security_policy={
        "default-src": "'self'",
        "object-src": "'none'",
    },
    referrer_policy="strict-origin-when-cross-origin",
)

CORS(app)
