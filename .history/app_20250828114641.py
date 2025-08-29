from flask import Flask, render_template, request, jsonify
import pandas as pd
from datetime import datetime

app = Flask(__name__)

# Load hotel data from CSV
df = pd.read_csv("hotels.csv")

@app.route('/')
def index():
    hotels = df["Hotel"].unique().tolist()
    return render_template("index.html", hotels=hotels)

@app.route('/get_room_types', methods=['POST'])
def get_room_types():
    hotel = request.json['hotel']
    room_types = df[df["Hotel"] == hotel]["RoomType"].tolist()
    return jsonify(room_types)

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json
    hotel = data['hotel']
    room_type = data['room_type']
    check_in = datetime.strptime(data['check_in'], "%Y-%m-%d")
    check_out = datetime.strptime(data['check_out'], "%Y-%m-%d")
    adults = int(data['adults'])
    children = int(data['children'])

    nights = (check_out - check_in).days

    row = df[(df["Hotel"] == hotel) & (df["RoomType"] == room_type)].iloc[0]
    base_price = float(row["BasePrice"])
    extra_adult = float(row["ExtraAdult"])
    extra_child = float(row["ExtraChild"])

    total_price = (base_price + (max(adults-2, 0)*extra_adult) + (children*extra_child)) * nights
    return jsonify({"price": float(total_price)})

if __name__ == '__main__':
    app.run(debug=True)

