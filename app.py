from flask import Flask, render_template, request
import requests

app = Flask(__name__)

api_url = "https://gmoore1-salary-prediction-api-eudrdrb6c4a9d0e0.eastus2-01.azurewebsites.net/predict"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = {
        "age": int(request.form["age"]),
        "gender": int(request.form["gender"]),
        "country": int(request.form["country"]),
        "highest_deg": int(request.form["highest_deg"]),
        "coding_exp": int(request.form["code_experience"]),
        "title": int(request.form["title"]),
        "company_size": int(request.form["company_size"])
    }

    response = requests.post(api_url, json=data)
    print("Status code:", response.status_code)
    print("Response text:", response.text)
    result = response.json()
    prediction = "${:,.2f}".format(result["predicted_salary"])

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)