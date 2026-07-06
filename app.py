from flask import Flask, render_template, request, url_for, redirect, session
import json
import os
from werkzeug.utils import secure_filename
from pipeline.predict import predict_pipeline
from disease_info import disease_info

app = Flask(__name__)
app.secret_key = "leafguard-secret-key"

UPLOAD_FOLDER = os.path.join("static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/", methods=["GET", "POST"])
def index():
    result = session.pop("result", None)

    if request.method == "POST":
        file = request.files["image"]
        model_name = request.form.get("model", "resnet")

        if file:
            filename = secure_filename(file.filename)
            path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(path)

            result = predict_pipeline(path, disease_model_name=model_name)
            result["model"] = model_name
            result["image_url"] = url_for("static", filename=f"uploads/{filename}")

            if result.get("disease") in disease_info:
                result["info"] = disease_info[result["disease"]]

            with open("logs.txt", "a", encoding="utf-8") as log_file:
                log_file.write(json.dumps(result) + "\n")

            session["result"] = result

            return redirect(url_for("index"))

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)