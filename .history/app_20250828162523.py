from flask import Flask, render_template, request, jsonify
import pandas as pd

app = Flask(__name__)

# Load hotel pricing data from CSV (you can store hotel, roomType, baseRate, extraAdult, extraChild)
df = pd.read_csv("hotel_rates.csv")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/book')
def book():
    hotel = request.args.get('hotel')  # get hotel name from query param
    return render_template('booking.html', hotel=hotel)

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    hotel = data.get("hotel")          # hotel name from booking.html hidden field
    roomType = data.get("roomType")
    adults = int(data.get("adults"))
    children = int(data.get("children"))
    nights = int(data.get("nights"))

    # 🔹 Fetch rates from CSV for this hotel + roomType
    row = df[(df['Hotel'] == hotel) & (df['RoomType'] == roomType)]

    if row.empty:
        return jsonify({"error": "No rate found for this hotel/room type"}), 400

    base_rate = int(row.iloc[0]['BaseRate'])
    extra_adult = int(row.iloc[0]['ExtraAdult'])
    extra_child = int(row.iloc[0]['ExtraChild'])

    # 🔹 Calculate price
    total = (base_rate * nights) + ((adults - 1) * extra_adult * nights) + (children * extra_child * nights)

    return jsonify({"total": total})

if __name__ == '__main__':
    app.run(debug=True)

