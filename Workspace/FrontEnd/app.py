from flask import Flask, render_template, Response, request
from flask_bootstrap import Bootstrap


import sys
from os import listdir
from os.path import dirname, realpath, join, isfile

current_file_dir = dirname(realpath(__file__))
file_dir = join(current_file_dir, "../../..")
sys.path.insert(0, file_dir)

from Workspace.common import logger
from Workspace.data_type import locationType, flatType

app = Flask(__name__)
Bootstrap(app)


@app.route("/")
def home_page():
    logger.debug("home_page")
    return render_template("home.html")


@app.route("/browse", methods=["POST", "GET"])
def browse_page() -> Response:
    logger.debug("browse_page")
    selection = dict(**request.form)
    logger.debug(selection)
    # selection1 = request.form.get("location_types_str")
    # logger.debug(selection1)
    return render_template(
        "browse.html",
        locations=[location_type.value for location_type in locationType],
        flat_types=[flat_type.value for flat_type in flatType],
    )


@app.route("/result")
def result_page() -> Response:
    # train()
    logger.debug("result_page")
    return render_template("result.html")  # Search by location, type, remaining lease


if __name__ == "__main__":
    app.run(debug=True)
