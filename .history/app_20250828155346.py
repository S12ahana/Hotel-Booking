from flask import Flask, render_template, request, jsonify
import pandas as pd

app = Flask(__name__)

# Load hotel data from CSV
HOTELS_DF = pd.read_csv("hotels.csv")

@app.route("/")
def index():
    # Show hotel list page
    return render_template("index.html")

@app.route("/book")
def book():
    hotel_name = request.args.get("hotel")
    # Get room types for the selected hotel
    hotel_rooms = HOTELS_DF[HOTELS_DF["Hotel"] == hotel_name][["RoomType"]].drop_duplicates()
    room_types = hotel_rooms["RoomType"].tolist()
    return render_template("booking.html", hotel=hotel_name, room_types=room_types)

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.json
    hotel = data["hotel"]
    room_type = data["roomType"]  # 🔥 fix: match frontend JS
    adults = int(data["adults"])
    children = int(data["children"])
    nights = int(data.get("nights", 1))  # default 1 night if missing

    # Fetch pricing from CSV
    row = HOTELS_DF[(HOTELS_DF["Hotel"] == hotel) & (HOTELS_DF["RoomType"] == room_type)].iloc[0]
    base_price = row["BasePrice"]
    extra_adult = row["ExtraAdult"]
    extra_child = row["ExtraChild"]

    # Total = base + extras per night * nights
    total_price = (base_price + (adults - 1) * extra_adult + children * extra_child) * nights
    return jsonify({"total": int(total_price)})

if __name__ == "__main__":
    app.run(debug=True)
