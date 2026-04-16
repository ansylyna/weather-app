import flask
import os
from business import get_weather

app = flask.Flask(__name__)

@app.route("/")
def home():
    return flask.render_template("index.html")

@app.route("/weather", methods=["POST"])
def weather():
    city = flask.request.form.get("city")
    data = get_weather(city)
    return flask.render_template("weather.html", data=data)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)