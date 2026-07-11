from flask import Flask, render_template, request
import numpy as np
import pickle

# Create Flask Application
app = Flask(__name__)

# Load Trained Model
model = pickle.load(open("rdf.pkl", "rb"))

# ---------------- Home Page ---------------- #

@app.route("/")
def home():
    return render_template("home.html")


# ---------------- Prediction Page ---------------- #

@app.route("/predict")
def predict():
    return render_template("predict.html")


# ---------------- Prediction Function ---------------- #

@app.route("/submit", methods=["POST"])
def submit():

    if request.method == "POST":

        Gender = int(request.form["Gender"])
        Married = int(request.form["Married"])
        Dependents = int(request.form["Dependents"])
        Education = int(request.form["Education"])
        Self_Employed = int(request.form["Self_Employed"])
        ApplicantIncome = float(request.form["ApplicantIncome"])
        CoapplicantIncome = float(request.form["CoapplicantIncome"])
        LoanAmount = float(request.form["LoanAmount"])
        Loan_Amount_Term = float(request.form["Loan_Amount_Term"])
        Credit_History = int(request.form["Credit_History"])
        Property_Area = int(request.form["Property_Area"])

        # Create Input Array
        values = np.array([[
            Gender,
            Married,
            Dependents,
            Education,
            Self_Employed,
            ApplicantIncome,
            CoapplicantIncome,
            LoanAmount,
            Loan_Amount_Term,
            Credit_History,
            Property_Area
        ]])

        # Predict
        prediction = model.predict(values)

        if prediction[0] == 1:
            result = "Loan Approved"
        else:
            result = "Loan Rejected"

        return render_template("submit.html", prediction=result)


# ---------------- Run Application ---------------- #

if __name__ == "__main__":
    app.run(debug=True)