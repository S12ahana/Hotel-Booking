from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/book')
def book():
    hotel = request.args.get("hotel")
    return render_template('booking.html', hotel=hotel)

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    room_type = data["roomType"]
    adults = int(data["adults"])
    children = int(data["children"])
    nights = int(data["nights"])

    # Example pricing
    base_prices = {"Single": 1000, "Double": 1800}
    extra_adult = 500
    extra_child = 300

    total = base_prices[room_type] * nights
    total += (adults - 1) * extra_adult * nights
    total += children * extra_child * nights

    return {"total": total}

if __name__ == '__main__':
    app.run(debug=True)
