from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
# Enable CORS so your local HTML file can communicate securely with the server port
CORS(app)

# In-memory database array initialized as a completely clean, empty list
water_reports = []

@app.route('/api/reports', methods=['GET'])
def get_reports():
    """Fetch all filed infrastructure records from the data array."""
    return jsonify(water_reports)

@app.route('/api/reports', methods=['POST'])
def add_report():
    """Ingest a new environmental complaint and append it to server memory."""
    data = request.json
    if not data.get('location') or not data.get('issueType'):
        return jsonify({"error": "Missing required fields"}), 400
        
    new_report = {
        "id": len(water_reports) + 1,
        "timestamp": data.get('timestamp'),
        "location": data.get('location'),
        "issueType": data.get('issueType'),
        "status": "Pending Investigation"
    }
    water_reports.insert(0, new_report)
    return jsonify({"message": "Report synchronized with server context", "report": new_report}), 201

@app.route('/api/reports/<int:report_id>/resolve', methods=['PUT'])
def resolve_report(report_id):
    """Locate target structural ID and mutate its status flag to Resolved."""
    for report in water_reports:
        if report['id'] == report_id:
            report['status'] = 'Resolved'
            return jsonify({"message": f"Incident {report_id} marked as Resolved"})
    return jsonify({"error": "Record not found"}), 404

@app.route('/api/reports/<int:report_id>', methods=['DELETE'])
def delete_report(report_id):
    """Purge resolved data tokens out of the server storage matrix."""
    global water_reports
    water_reports = [r for r in water_reports if r['id'] != report_id]
    return jsonify({"message": f"Incident {report_id} purged from state buffer"})

if __name__ == '__main__':
    # Spin up backend listening framework on port 5000
    app.run(debug=True, port=5000)