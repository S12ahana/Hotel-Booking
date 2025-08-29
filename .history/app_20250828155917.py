from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/book")
def book():
    hotel = request.args.get("hotel", "Hotel")
    return render_template("booking.html", hotel=hotel)

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    room_type = data["roomType"]
    adults = int(data["adults"])
    children = int(data["children"])
    nights = int(data["nights"])

    # Simple pricing (you can replace this with Excel logic later)
    prices = {"Single": 2000, "Double": 3500}
    total = prices.get(room_type, 0) * nights
    total += adults * 500 * nights
    total += children * 200 * nights

    return {"total": total}

if __name__ == "__main__":
    app.run(debug=True)
