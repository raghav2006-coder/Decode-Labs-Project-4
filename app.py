import google.generativeai as genai
from flask import Flask, render_template, request

genai.configure(api_key="YOUR_GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        code = request.form["code"]

        prompt = f"""
You are an expert software engineer.

Analyze this code.

Return in this format:

Bug Report:
Explanation:
Optimized Code:

Code:
{code}
"""

        response = model.generate_content(prompt)

        result = response.text

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)