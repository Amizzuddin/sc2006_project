import sys
from queue import Queue
from typing import Optional, cast

from flask import Flask, Response, render_template, request
from flask_bootstrap import Bootstrap

from Workspace.data_type import ResponseResult, flatType, locationType
from Workspace.logger import logger

# request, url_for,redirect,
app = Flask(__name__)
Bootstrap(app)
request_queue: Queue = Queue()
response_queue: Queue = Queue()
predicted_price = None
weather_forecast = None


@app.route("/")
def home_page() -> str:
    return render_template("home.html")


@app.route("/browse", methods=["GET", "POST"])
def browse_page() -> Response:
    user_request = dict(**request.form)
    logger.debug(f"{request.method} VS {user_request}")
    response: Optional[ResponseResult] = None
    if request.method == "POST":  # not empty request
        logger.debug(user_request)

        if "Workspace.Tests.UnitTest" not in sys.modules.keys():
            request_queue.put(user_request)
            response = cast(ResponseResult, response_queue.get())
            logger.debug(response)
            # return render_template(
            #     "browse.html",
            #     locations=[location_type.value for location_type in locationType],
            #     flat_types=[flat_type.value for flat_type in flatType],
            #     predicted_price="$200",
            #     weather_forecast="Test",
            # )
            # return redirect(
            #     url_for("browse_page", _external=True)
            # )

        # else:
        #     return render_template(
        #         "browse.html",
        #         locations=[location_type.value for location_type in locationType],
        #         flat_types=[flat_type.value for flat_type in flatType],
        #     )

    logger.debug(f"{response} VS {response is None}")

    if response is not None:
        predicted_price = response.predicted_resale_price
        weather_forecast = response.location_weather_forecast
        logger.debug("HEre")
    else:
        predicted_price = None
        weather_forecast = None
    logger.debug(predicted_price)

    return render_template(
        "browse.html",
        locations=[location_type.value for location_type in locationType],
        flat_types=[flat_type.value for flat_type in flatType],
        # predicted_price=(None if response is None else response.predicted_resale_price)
        predicted_price=predicted_price,
        weather_forecast=weather_forecast,
    )


# @app.route("/browse", methods=["GET"])
# def browse_page() -> Response:

#     # response: Optional[ResponseResult] = None
#     # if response_queue.not_empty:
#     response = cast(ResponseResult, response_queue.get_nowait())
#     logger.debug(response)

#     return render_template(
#         "browse.html",
#         locations=[location_type.value for location_type in locationType],
#         flat_types=[flat_type.value for flat_type in flatType],
#         predicted_price=response.predicted_resale_price,
#         weather_forecast=response.location_weather_forecast
#     )

# @app.route("/result", methods=["POST"])
# def result_page() -> Response:
#     user_request = dict(**request.form)

#     logger.debug(user_request)

#     if "Workspace.Tests.UnitTest" in sys.modules.keys():
#         return redirect(url_for("browse_page"))

#     request_queue.put(user_request)


#     return render_template(
#         "browse.html",
#         locations=[location_type.value for location_type in locationType],
#         flat_types=[flat_type.value for flat_type in flatType],
#     )

if __name__ == "__main__":
    app.run(debug=True)
