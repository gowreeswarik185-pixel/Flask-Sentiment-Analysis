from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)


def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = round(blob.sentiment.polarity, 3)
    subjectivity = round(blob.sentiment.subjectivity, 3)

    if polarity > 0.05:
        label = "Positive"
    elif polarity < -0.05:
        label = "Negative"
    else:
        label = "Neutral"

    return {
        "text": text,
        "label": label,
        "polarity": polarity,
        "subjectivity": subjectivity,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        user_text = request.form.get("user_text", "").strip()
        if user_text:
            result = analyze_sentiment(user_text)
    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)