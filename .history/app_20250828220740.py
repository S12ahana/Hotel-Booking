from flask import Flask, render_template, request, jsonify
import pandas as pd
from datetime import datetime

app = Flask(__name__)

# Load CSV data
hotel_data = pd.read_csv("hotels.csv")  # Ensure columns: Hotel, RoomType, BasePrice, ExtraAdult, ExtraChild

@app.route('/')
def index():
    # Pass hotel names to template
    hotels = hotel_data['Hotel'].unique().tolist()
    return render_template('index.html', hotels=hotels)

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


if __name__ == '__main__':
    app.run(debug=True)

