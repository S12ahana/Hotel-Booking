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
    try:
        data = request.json
        hotel = data.get('hotel')
        room_type = data.get('room_type')
        check_in = data.get('check_in')
        check_out = data.get('check_out')
        adults = int(data.get('adults', 0))
        children = int(data.get('children', 0))

        # Validate inputs
        if not hotel or not room_type:
            return jsonify({"error": "Please select a hotel and room type."}), 400
        if not check_in or not check_out:
            return jsonify({"error": "Please select both check-in and check-out dates."}), 400

        check_in = datetime.strptime(check_in, "%Y-%m-%d")
        check_out = datetime.strptime(check_out, "%Y-%m-%d")
        nights = (check_out - check_in).days
        if nights <= 0:
            return jsonify({"error": "Check-out date must be after check-in date."}), 400

        # Fetch hotel row
        row = df[(df["Hotel"] == hotel) & (df["RoomType"] == room_type)]
        if row.empty:
            return jsonify({"error": "Invalid hotel or room type selection."}), 400

        row = row.iloc[0]
        base_price = row["BasePrice"]
        extra_adult = row["ExtraAdult"]
        extra_child = row["ExtraChild"]

        # Base price includes 2 adults, charge extra for more
        extra_adults = max(0, adults - 2)
        total_price = (base_price + extra_adults*extra_adult + children*extra_child) * nights

        return jsonify({"price": total_price})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)




