from flask import Blueprint, request, jsonify
from fhirclient.models import patient as fhir_patient
import requests

fhir_bp = Blueprint('fhir', __name__)

HOSPITAL_FHIR_URL = "https://your-hospital-fhir-server/R4"

@fhir_bp.route('/patient/<id>', methods=['GET'])
def get_patient_data(id):
    try:
        # Headers for authorization, e.g., OAuth2 token
        headers = {"Authorization": "Bearer YOUR_ACCESS_TOKEN"}
        
        # Make a GET request to the FHIR server
        response = requests.get(f"{HOSPITAL_FHIR_URL}/Patient/{id}", headers=headers)
        response.raise_for_status() # Raise an exception for bad status codes
        
        patient_data = response.json()
        return jsonify(patient_data)
        
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"FHIR API error: {str(e)}"}), 500

@fhir_bp.route('/patient_records', methods=['POST'])
def save_patient_data():
    # Similar logic for sending data to the hospital system
    pass