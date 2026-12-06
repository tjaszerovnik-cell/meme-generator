import os
from flask import Flask, render_template, request, url_for
from PIL import Image, ImageDraw, ImageOps

app = Flask(__name__)

os.makedirs(app.static_folder, exist_ok=True)

@app.get("/")
def obrazec():
    return render_template("index.html")

@app.post("/meme")
def create_meme():
    file = request.files.get("slika")
    upper_text = request.form.get("zgoraj", "")
    lower_text = request.form.get("spodaj", "")

    if not file or not upper_text or not lower_text:
        return "Izberi sliko in vpiši oba napisa.", 400

    slika = Image.open(file.stream)
    slika = slika.convert("RGB")

    img = ImageOps.pad(slika, (900, 700), color="black")
    drawing = ImageDraw.Draw(img)

    drawing.text((450, 30), upper_text, anchor = "mt", font_size = 50, fill = "white", stroke_width = 2, stroke_fill = "black")
    drawing.text((450, 670), lower_text, anchor = "mb", font_size = 50, fill = "white", stroke_width = 2, stroke_fill = "black")

    img.save(os.path.join(app.static_folder, "meme.png"))
    saved_url = url_for("static", filename="meme.png")

    return render_template("index.html", meme_url=saved_url)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))

