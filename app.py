from flask import Flask
from flask import render_template

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

app = Flask(__name__)


@app.route("/")
def hello_world():
    return render_template("index.html")
