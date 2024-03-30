import os

from flask import Flask, Response, jsonify, request
from flask_cors import CORS

# import random
from predict import predictPrice
from train import train

# Configuration
DEBUG = True

# Initiate the app
app = Flask(__name__)
app.config.from_object(__name__)

CORS(app, resources={r"/*": {"origins": "*"}})


HDBs = [
    {
        "town": "ANG MO KIO",
        "flat_type": "2 ROOM",
        "storey_range": "10 TO 12",
        "floor_area_sqm": 44.0,
        "lease_commence_date": 1979,
        "resale_price": 232000.0,
    },
    # town, flat_type,storey_range,floor_area_sqm,lease_commence_date
]


# sanity check route
@app.route("/", methods=["GET"])
def home() -> Response:
    return jsonify({"message": "Welcome to the Apartment Pricing API!"})


@app.route("/hdbs", methods=["GET", "POST"])
def all_hdbs() -> Response:
    response_object = {"status": "success"}
    if request.method == "POST":
        post_data = request.get_json()
        HDBs.append(
            {
                "town": post_data.get("town"),
                "flat_type": post_data.get("flat_type"),
                "storey_range": post_data.get("storey_range"),
                "floor_area_sqm": post_data.get("floor_area_sqm"),
                "lease_commence_date": post_data.get("lease_commence_date"),
                "resale_price": round(
                    predictPrice(
                        town=post_data.get("town"),
                        flat_type=post_data.get("flat_type"),
                        storey_range=post_data.get("storey_range"),
                        floor_area_sqm=post_data.get("floor_area_sqm"),
                        lease_commence_date=post_data.get("lease_commence_date"),
                    )
                    * 1.01
                ),  # To return from model
            }
        )

        response_object["message"] = "Priced!"

    # TODO: error: Incompatible types in assignment
    # (expression has type "list[dict[str, object]]", target has type "str")  [assignment]
    # else:
    #     response_object["hdbs"] = HDBs
    return jsonify(response_object)


@app.route("/train", methods=["GET"])
def train_model() -> Response:
    response_object: dict[str, str] = {"status": "success"}
    response_object["score"] = train()
    return jsonify(response_object)


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    print("Starting app on port %d" % port)

    if port != 5000:
        app.run(debug=False, port=port, host="0.0.0.0")
    else:
        app.run()
