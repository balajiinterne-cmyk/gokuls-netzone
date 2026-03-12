from flask import Flask, jsonify, request, send_from_directory
import json, os, time, random
from datetime import datetime

app = Flask(__name__, static_folder='static')
DATA_FILE = 'data.json'

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    return init_data()

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def init_data():
    data = {
        "seats": [
            {"id": i+1, "status": "available", "type": "gaming" if i < 20 else "browsing", "user": None, "since": None}
            for i in range(50)
        ],
        "bookings": [],
        "messages": [],
        "stats": {"total_visitors": 3847, "today_visitors": 0, "revenue_today": 0}
    }
    # Pre-occupy some seats randomly for demo
    for i in random.sample(range(50), 18):
        data["seats"][i]["status"] = "occupied"
        data["seats"][i]["since"] = int(time.time()) - random.randint(600, 7200)
    save_data(data)
    return data

# Serve main site
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/admin')
def admin():
    return send_from_directory('static', 'admin.html')

# API: Get all seats
@app.route('/api/seats')
def get_seats():
    data = load_data()
    return jsonify(data["seats"])

# API: Update seat status
@app.route('/api/seats/<int:seat_id>', methods=['POST'])
def update_seat(seat_id):
    data = load_data()
    body = request.json
    seat = next((s for s in data["seats"] if s["id"] == seat_id), None)
    if not seat:
        return jsonify({"error": "Seat not found"}), 404
    old_status = seat["status"]
    seat["status"] = body.get("status", seat["status"])
    seat["user"] = body.get("user", seat["user"])
    if seat["status"] == "occupied" and old_status != "occupied":
        seat["since"] = int(time.time())
    elif seat["status"] == "available":
        seat["since"] = None
        seat["user"] = None
        data["stats"]["total_visitors"] += 1
        data["stats"]["today_visitors"] += 1
    save_data(data)
    return jsonify(seat)

# API: Stats
@app.route('/api/stats')
def get_stats():
    data = load_data()
    seats = data["seats"]
    occupied = sum(1 for s in seats if s["status"] == "occupied")
    gaming_free = sum(1 for s in seats if s["status"] == "available" and s["type"] == "gaming")
    browsing_free = sum(1 for s in seats if s["status"] == "available" and s["type"] == "browsing")
    return jsonify({
        "total": len(seats),
        "occupied": occupied,
        "available": len(seats) - occupied,
        "gaming_free": gaming_free,
        "browsing_free": browsing_free,
        "total_visitors": data["stats"]["total_visitors"],
        "today_visitors": data["stats"]["today_visitors"],
    })

# API: Submit booking/message
@app.route('/api/book', methods=['POST'])
def book():
    data = load_data()
    body = request.json
    booking = {
        "id": len(data["bookings"]) + 1,
        "name": body.get("name", ""),
        "phone": body.get("phone", ""),
        "message": body.get("message", ""),
        "type": body.get("type", "browsing"),
        "time": datetime.now().strftime("%d %b %Y, %I:%M %p"),
        "status": "pending"
    }
    data["bookings"].append(booking)
    save_data(data)
    return jsonify({"success": True, "booking": booking})

# API: Get bookings (admin)
@app.route('/api/bookings')
def get_bookings():
    data = load_data()
    return jsonify(data["bookings"][-20:])

# API: Ticker messages
@app.route('/api/ticker')
def ticker():
    data = load_data()
    seats = data["seats"]
    occupied = sum(1 for s in seats if s["status"] == "occupied")
    free = len(seats) - occupied
    return jsonify({
        "messages": [
            f"🟢 {free} SEATS AVAILABLE RIGHT NOW",
            f"🎮 GAMING ZONE: {sum(1 for s in seats if s['status']=='available' and s['type']=='gaming')} FREE RIGS",
            "⚡ 1 GBPS FIBER — ALWAYS ON",
            f"👥 {data['stats']['total_visitors']} TOTAL VISITORS SERVED",
            "🖨️ PRINT · SCAN · XEROX · LAMINATION",
            "☕ SNACKS & BEVERAGES AVAILABLE",
            "📍 OWNED BY GOKUL — OPEN 24/7",
        ]
    })

if __name__ == '__main__':
    os.makedirs('static', exist_ok=True)
    init_data()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
