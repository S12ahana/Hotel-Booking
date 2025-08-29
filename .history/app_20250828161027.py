from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Home page (index.html)
@app.route('/')
def index():
    return render_template('index.html')

# Booking page (booking.html)
@app.route('/book')
def book():
    hotel = request.args.get('hotel')  # Get hotel name from query param
    return render_template('booking.html', hotel=hotel)

# Price calculation
@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    roomType = data.get("roomType")
    adults = int(data.get("adults"))
    children = int(data.get("children"))
    nights = int(data.get("nights"))

    # Example rates (you can load from Excel later)
    rates = {
        "Single": 2000,
        "Double": 3500
    }
    extra_adult = 500
    extra_child = 300

    base_rate = rates.get(roomType, 0)
    total = (base_rate * nights) + ((adults - 1) * extra_adult * nights) + (children * extra_child * nights)

    return jsonify({"total": total})

if __name__ == '__main__':
    app.run(debug=True)
