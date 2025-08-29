from flask import Flask, render_template, request, jsonify
import pandas as pd
from datetime import datetime

app = Flask(__name__)

# Load CSV data
#hotel_data = pd.read_csv("hotels.csv") 

import pandas as pd

hotel_data = pd.read_excel("C:\Users\sahan\OneDrive\Desktop\Taks1\Hoteldet.xlsx", engine='openpyxl')
# Columns: Hotel, RoomType, BasePrice, ExtraAdult, ExtraChild

@app.route('/')
def index():
    hotels = hotel_data['Hotel'].unique().tolist()
    return render_template('index.html', hotels=hotels)

@app.route('/booking')
def booking():
    hotels = hotel_data['Hotel'].unique().tolist()
    return render_template('booking.html', hotels=hotels)

@app.route('/get_room_types', methods=['POST'])
def get_room_types():
    data = request.get_json()
    hotel_name = data.get('hotel')
    if not hotel_name:
        return jsonify({"error": "No hotel provided"}), 400

    row = hotel_data[hotel_data['Hotel'] == hotel_name]
    if row.empty:
        return jsonify({"error": "Hotel not found"}), 404

    room_types = row['RoomType'].unique().tolist()
    return jsonify(room_types)

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    hotel_name = data.get("hotel")
    room_type = data.get("roomType")
    adults = int(data.get("adults", 1))
    children = int(data.get("children", 0))
    nights = int(data.get("nights", 1))

    row = hotel_data[(hotel_data["Hotel"] == hotel_name) & (hotel_data["RoomType"] == room_type)]
    if row.empty:
        return jsonify({"error": "Hotel or Room Type not found!"}), 404

    base_price = float(row["BasePrice"].values[0])
    extra_adult = float(row["ExtraAdult"].values[0])
    extra_child = float(row["ExtraChild"].values[0])

    total = (base_price * nights) + ((max(adults-1,0)) * extra_adult * nights) + (children * extra_child * nights)
    return jsonify({"total": total})

if __name__ == '__main__':
    app.run(debug=True)



