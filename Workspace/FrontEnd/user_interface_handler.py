import sys
from queue import Queue
from typing import cast

from flask import Flask, Response, render_template, request
from flask_bootstrap import Bootstrap

from Workspace.data_type import ResponseResult, flatType, locationType
from Workspace.logger import logger

app = Flask(__name__)
Bootstrap(app)
request_queue: Queue = Queue()
response_queue: Queue = Queue()


@app.route("/")
def home_page() -> str:
    return render_template("home.html")


@app.route("/browse", methods=["POST", "GET"])
def browse_page() -> Response:
    user_request = dict(**request.form)

    if request.method == "POST":  # not empty request
        logger.debug(user_request)

        if "Workspace.Tests.UnitTest" not in sys.modules.keys():
            request_queue.put(user_request)
            response = cast(ResponseResult, response_queue.get())
            logger.debug(response)
            return render_template(
                "browse.html",
                locations=[location_type.value for location_type in locationType],
                flat_types=[flat_type.value for flat_type in flatType],
                predicted_price="$200",
                weather_forecast="Test",
            )

    return render_template(
        "browse.html",
        locations=[location_type.value for location_type in locationType],
        flat_types=[flat_type.value for flat_type in flatType],
    )


if __name__ == "__main__":
    app.run(debug=True)
