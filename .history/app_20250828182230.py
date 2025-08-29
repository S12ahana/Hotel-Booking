from flask import Flask, render_template, request, redirect, url_for, session
import pandas as pd

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Load hotel data
hotels_df = pd.read_csv("hotels.csv")  # Assume CSV has columns: Hotel, RoomType, Price
hotels_list = hotels_df['Hotel'].unique().tolist()

@app.route("/")
def home():
    return render_template("index.html", hotels=hotels_list)

@app.route("/booking", methods=["GET", "POST"])
def booking():
    hotel_name = request.args.get("hotel")
    if not hotel_name:
        return redirect(url_for("home"))

    room_types = hotels_df[hotels_df['Hotel']==hotel_name]['RoomType'].unique().tolist()
    return render_template("booking.html", hotel=hotel_name, room_types=room_types)

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    hotel = data.get("hotel")
    room_type = data.get("room_type")
    adults = int(data.get("adults", 1))
    children = int(data.get("children", 0))
    
    # For simplicity, assume price per night from CSV
    row = hotels_df[(hotels_df['Hotel']==hotel) & (hotels_df['RoomType']==room_type)]
    if row.empty:
        return {"error": "Invalid selection"}
    
    price_per_night = float(row['Price'].values[0])
    
    from datetime import datetime
    check_in = datetime.strptime(data.get("check_in"), "%Y-%m-%d")
    check_out = datetime.strptime(data.get("check_out"), "%Y-%m-%d")
    nights = (check_out - check_in).days
    if nights <= 0:
        return {"error": "Check-out date must be after check-in"}

    total_price = price_per_night * nights * (adults + 0.5*children)
    return {"price": round(total_price, 2)}

if __name__ == "__main__":
    app.run(debug=True)
