from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/book')
def book():
    hotel = request.args.get("hotel")
    return f"<h2>You are booking: {hotel}</h2> <p>Booking form will come here...</p>"

if __name__ == "__main__":
    app.run(debug=True)

