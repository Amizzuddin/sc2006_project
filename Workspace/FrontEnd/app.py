from flask import Flask, render_template
from flask_bootstrap import Bootstrap


app = Flask(__name__)
Bootstrap(app)


@app.route("/")
def home_page():
    return render_template("home.html")


@app.route("/browse")
def browse_page():
    return render_template("browse.html")  # Search by location, type, remaining lease


@app.route("/result")
def result_page():
    # train()
    print()
    return render_template("result.html")  # Search by location, type, remaining lease


if __name__ == "__main__":
    app.run(debug=True)
