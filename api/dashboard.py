from flask import Blueprint, jsonify, send_file
from services.report_generator import ReportGenerator

dashboard_bp = Blueprint('dashboard', __name__)
report_generator = ReportGenerator()

# Mock data - in a real app, this would query a database
mock_dashboard_data = {
    "annual_cases": {"labels": [2018, 2019, 2020, 2021, 2022, 2023], "data": [700, 1000, 1200, 1400, 1600, 1500]},
    "cases_by_severity": {"labels": ["Mild", "Moderate", "Severe"], "data": [40, 35, 25]},
    "cases_by_age_group": {"labels": ["0-14", "15-29", "30-44", "45+"], "data": [120, 350, 200, 80]},
    "case_summary": {"total": 5324, "active": 1245, "resolved": 4079}
}

@dashboard_bp.route('/data', methods=['GET'])
def get_dashboard_data():
    return jsonify(mock_dashboard_data)

@dashboard_bp.route('/report/<format>', methods=['GET'])
def generate_report(format):
    if format not in ['pdf', 'excel']:
        return jsonify({"error": "Invalid format"}), 400
    
    file_path = report_generator.create_report(mock_dashboard_data, format)
    
    return send_file(file_path, as_attachment=True)