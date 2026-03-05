from flask import Flask, render_template, request
import os
from model import generate_caption

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/", methods=["GET", "POST"])
def index():
    caption = ""

    if request.method == "POST":
        file = request.files["image"]

        if file:
            path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(path)

            caption = generate_caption(path)

    return render_template("index.html", caption=caption)


if __name__ == "__main__":
    app.run(debug=True)