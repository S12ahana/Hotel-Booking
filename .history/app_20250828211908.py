from flask import Flask, render_template, request, jsonify
import pandas as pd

app = Flask(__name__)

# Load CSV data
hotel_data = pd.read_csv("hotels.csv")  # Ensure your CSV has columns: ID, Hotel, RoomType, BaseRate, ExtraAdult, ExtraChild

@app.route('/')
def index():
    # Pass the full hotel dataframe so template can use IDs and names
    hotels = hotel_data[['ID', 'Hotel']].to_dict(orient='records')
    return render_template('index.html', hotels=hotels)

@app.route('/booking')
def book():
    # Get hotel ID from query parameter
    hotel_id = request.args.get('hotel')
    if not hotel_id:
        return "No hotel selected!", 400
    
    try:
        hotel_id = int(hotel_id)
    except ValueError:
        return "Invalid hotel ID!", 400

    # Find hotel name from CSV
    hotel_row = hotel_data[hotel_data['ID'] == hotel_id]
    if hotel_row.empty:
        return "Hotel not found!", 404

    hotel_name = hotel_row['Hotel'].values[0]
    return render_template('booking.html', hotel_id=hotel_id, hotel_name=hotel_name)

@app.route('/get_room_types', methods=['POST'])
def get_room_types():
    data = request.get_json()
    hotel_id = data.get('hotel_id')
    if not hotel_id:
        return jsonify({"error": "No hotel ID provided"}), 400

    hotel_id = int(hotel_id)
    row = hotel_data[hotel_data['ID'] == hotel_id]
    if row.empty:
        return jsonify({"error": "Hotel not found"}), 404

    room_types = row['RoomType'].unique().tolist()
    return jsonify(room_types)

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    hotel_id = int(data.get("hotel_id"))
    room_type = data.get("roomType")
    adults = int(data.get("adults", 1))
    children = int(data.get("children", 0))
    nights = int(data.get("nights", 1))

    # Find matching row
    row = hotel_data[(hotel_data["ID"] == hotel_id) & (hotel_data["RoomType"] == room_type)]
    if row.empty:
        return jsonify({"error": "Hotel/Room not found in CSV!"}), 404

    # Extract rates
    base_rate = float(row["BaseRate"].values[0])
    extra_adult = float(row["ExtraAdult"].values[0])
    extra_child = float(row["ExtraChild"].values[0])

    # Calculate total
    total = (base_rate * nights) + ((max(adults-1,0)) * extra_adult * nights) + (children * extra_child * nights)
    return jsonify({"total": total})

if __name__ == '__main__':
    app.run(debug=True)

