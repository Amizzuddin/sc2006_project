from flask import Flask, Response, render_template, request
from flask_bootstrap import Bootstrap

from Workspace.data_type import flatType, locationType
from Workspace.logger import logger

app = Flask(__name__)
Bootstrap(app)


@app.route("/")
def home_page() -> str:
    return render_template("home.html")


@app.route("/browse", methods=["POST", "GET"])
def browse_page() -> Response:
    selection = dict(**request.form)

    if selection:  # not empty request
        logger.debug(selection)

    # selection1 = request.form.get("calculate")
    # logger.debug(selection1)
    return render_template(
        "browse.html",
        locations=[location_type.value for location_type in locationType],
        flat_types=[flat_type.value for flat_type in flatType],
    )


if __name__ == "__main__":
    app.run(debug=True)
