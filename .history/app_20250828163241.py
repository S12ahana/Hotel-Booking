import pandas as pd
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Load hotel data from CSV once
hotel_data = pd.read_csv("hotels.csv")  
# CSV format: Hotel,RoomType,BasePrice,ExtraAdult,ExtraChild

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

    # Fetch matching hotel & room from CSV
    row = hotel_data[
        (hotel_data["Hotel"] == hotel) &
        (hotel_data["RoomType"] == roomType)
    ].iloc[0]

    base_rate = row["BasePrice"]
    extra_adult = row["ExtraAdult"]
    extra_child = row["ExtraChild"]

    total = (base_rate * nights) \
          + ((adults - 1) * extra_adult * nights) \
          + (children * extra_child * nights)

    return jsonify({"total": int(total)})

if __name__ == '__main__':
    app.run(debug=True)

