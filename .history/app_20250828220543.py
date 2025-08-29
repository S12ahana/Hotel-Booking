from flask import Flask, render_template, request, jsonify
import pandas as pd

app = Flask(__name__)

# Load CSV data
hotel_data = pd.read_csv("hotel_rates.csv")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/book')
def book():
    hotel = request.args.get('hotel')
    return render_template('booking.html', hotel=hotel)

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    hotel = data.get("hotel")
    roomType = data.get("roomType")
    adults = int(data.get("adults"))
    children = int(data.get("children"))
    nights = int(data.get("nights"))

    # Find matching row in CSV
    row = hotel_data[
        (hotel_data["Hotel"] == hotel) &
        (hotel_data["RoomType"] == roomType)
    ]

    if row.empty:
        return jsonify({"error": "Hotel/Room not found in CSV!"})

    # Extract rates from CSV
    base_rate = int(row["BaseRate"].values[0])
    extra_adult = int(row["ExtraAdult"].values[0])
    extra_child = int(row["ExtraChild"].values[0])

    # Calculate total cost
    total = (base_rate * nights) + ((adults - 1) * extra_adult * nights) + (children * extra_child * nights)

    return jsonify({"total": total})

if __name__ == '__main__':
    app.run(debug=True)

