Hotel Booking Application
Overview:

The Hotel Booking Application is a web-based project that allows users to search hotels, check availability, view pricing dynamically, and book rooms seamlessly. The system is designed to handle hotel data from CSV files and calculate costs based on user inputs such as room type, number of guests, and stay duration.

This project demonstrates full-stack development, data handling with CSV, and real-time price calculation with an easy-to-use interface.

Features Implemented:

Hotel selection with dynamically populated options.

Multiple room types with defined rates (single, double, extra person, extra child).

Date-based availability with check-in and check-out validation.

Dynamic pricing with real-time calculation of booking cost based on:

Selected hotel

Room type

Number of adults and children

Duration of stay

Booking form for users to enter details and confirm reservations.

Flask backend integration for processing and communication with the frontend.

CSV-based data handling for hotel information and pricing, allowing easy updates.

Tech Stack:

Frontend: HTML, CSS, JavaScript

Backend: Python (Flask)

Database: CSV file integration using Pandas

Other Tools: Pandas for CSV data handling, JSON for data exchange



How It Works:

The user selects a hotel and enters booking details (check-in/out dates, room type, number of guests).

The application fetches hotel rates from CSV files using Pandas.

The total cost is calculated dynamically and displayed.

Booking details are processed and stored or confirmed.

Sample Outputs:

Hotel selection page with a dropdown list of hotels and availability.

Booking page with input fields for check-in/out, room type, and guest details.

Cost display showing the total price calculated in real time.


