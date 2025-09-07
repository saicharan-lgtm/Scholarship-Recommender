from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load scholarships data
df = pd.read_csv("scholarships.csv")

@app.route("/", methods=["GET", "POST"])
def index():
    scholarships = []
    if request.method == "POST":
        # Get user inputs from the form
        user_class = request.form["class"].strip()
        user_income = request.form["income"].strip()
        user_state = request.form["state"].strip()

        # Convert income to number safely
        try:
            user_income = int(user_income)
        except:
            user_income = 0

        # Filter scholarships based on inputs
        filtered = df[
            df["Eligibility Class"].str.contains(user_class, case=False) &
            (
                (df["Income Limit"] == "No Limit") |
                (
                    df["Income Limit"]
                    .astype(str)
                    .replace("No Limit", "9999999")
                    .astype(int) >= user_income
                )
            ) &
            (
                (df["State"] == "All India") |
                (df["State"].str.contains(user_state, case=False))
            )
        ]

        # Convert filtered scholarships to dict for HTML
        scholarships = filtered.to_dict(orient="records")

    return render_template("index.html", scholarships=scholarships)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
