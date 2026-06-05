from flask import Flask, render_template, request, jsonify
from services.groq_model import ask_llm
from services.image_model import analyze_image
import os

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_text = data.get("message", "")
    mode = data.get("mode", "english")

    response = ask_llm(user_text, mode)

    return jsonify({
        "response": response
    })


@app.route("/upload-image", methods=["POST"])
def upload_image():

    if "image" not in request.files:
        return jsonify({
            "response": "No image uploaded"
        })

    file = request.files["image"]

    path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    file.save(path)

    prediction = analyze_image(path)

    prompt = f"""
The uploaded image is related to:

{prediction}

Explain in detail:

1. What is visible in the image
2. Cultural significance
3. Related Indian traditions
4. State or region
5. Historical background
6. Interesting facts

Give a detailed answer in simple language.
"""

    detailed_answer = ask_llm(
        prompt,
        "english"
    )

    return jsonify({
        "response": detailed_answer
    })


if __name__ == "__main__":
    app.run(debug=True)