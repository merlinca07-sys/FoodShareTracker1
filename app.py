from flask import Flask, request, jsonify
import pandas as pd
from recommendation import recommend_donations

app = Flask(__name__)

donor_df = pd.read_csv("food_donations.csv")
ngo_df = pd.read_csv("ngo_demand.csv")

@app.route("/")
def home():
    return "FoodShare API Running 🚀"

@app.route("/add_donor", methods=["POST"])
def add_donor():
    global donor_df
    data = request.json
    donor_df = pd.concat([donor_df, pd.DataFrame([data])], ignore_index=True)
    return jsonify({"message": "Donor added"})

@app.route("/recommend", methods=["GET"])
def recommend():
    result = recommend_donations(donor_df, ngo_df)
    return result.to_json(orient="records")

if __name__ == "__main__":
    app.run(debug=True)