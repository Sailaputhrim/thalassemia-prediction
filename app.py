from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_babel import Babel, gettext as _
import joblib
import pandas as pd
import numpy as np

# --- Step 1: Initialize the Flask application ---
app = Flask(__name__)
CORS(app) # Enable CORS for the entire app

# --- Step 2: Configure the app and initialize extensions ---
app.config['SECRET_KEY'] = 'your_super_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
babel = Babel(app)

# --- Mock Data and Functions ---
mock_data = {
    "case_summary": {
        "total": 5324,
        "active": 1245,
        "resolved": 4079
    },
    "annual_cases": {
        "labels": ["2018", "2019", "2020", "2021", "2022", "2023"],
        "data": [700, 1000, 1200, 1400, 1600, 1500]
    },
    "cases_by_severity": {
        "labels": ["Mild", "Moderate", "Severe"],
        "data": [40, 35, 25]
    },
    "cases_by_age_group": {
        "labels": ["0-14", "15-29", "30-44", "45+"],
        "data": [120, 350, 200, 80]
    }
}

class MLService:
    def __init__(self):
        self.pipeline = self._load_model()
        # The pipeline handles features, so we don't need a separate list.

    def _load_model(self):
        try:
            pipeline = joblib.load('thalassemia_model.pkl')
            return pipeline
        except FileNotFoundError:
            print("Warning: 'thalassemia_model.pkl' not found. Creating a mock model.")
            
            # Mock pipeline to avoid crash
            class MockPipeline:
                def predict(self, df):
                    # Mock prediction based on 'hb' feature
                    if 'hb' in df.columns and df['hb'].iloc[0] < 12:
                        return np.array(['thalassemia'])
                    return np.array(['normal'])
            return MockPipeline()

    def predict_thalassemia(self, input_data):
        input_df = pd.DataFrame([input_data])
        # The pipeline handles all preprocessing, so we pass the raw DataFrame
        prediction = self.pipeline.predict(input_df)[0]
        return prediction

ml_service = MLService()

class ChatbotService:
    def get_answer(self, user_query):
        query = user_query.lower()
        if "thalassemia" in query:
            return "Thalassemia is a blood disorder passed down through families (inherited) in which the body makes an abnormal form or inadequate amount of hemoglobin."
        if "prevention" in query:
            return "Prevention includes carrier screening and genetic counseling before pregnancy."
        if "screening" in query:
            return "Carrier screening tests can determine if you or your partner carry the thalassemia gene."
        return "I'm sorry, I can only answer questions about thalassemia, prevention, and carrier screening."

chatbot_service = ChatbotService()

# --- API Endpoints ---
@app.route('/api/dashboard_data', methods=['GET'])
def get_dashboard_data():
    return jsonify(mock_data)

@app.route('/api/predict', methods=['POST', 'OPTIONS'])
def predict():
    if request.method == 'OPTIONS':
        return '', 204
    
    data = request.get_json()
    try:
        # Features from your CSV file
        expected_features = ['sex', 'hb', 'pcv', 'rbc', 'mcv', 'mch', 'mchc', 'rdw', 'wbc', 'neut', 'lymph', 'plt', 'hba', 'hba2', 'hbf']
        
        if not all(feature in data for feature in expected_features):
            missing = [f for f in expected_features if f not in data]
            return jsonify({"error": f"Missing required features: {', '.join(missing)}"}), 400
            
        prediction_result = ml_service.predict_thalassemia(data)
        return jsonify({"prediction": prediction_result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/chat', methods=['POST', 'OPTIONS'])
def chat():
    if request.method == 'OPTIONS':
        return '', 204

    data = request.get_json()
    user_query = data.get('query')
    if not user_query:
        return jsonify({"error": "No query provided"}), 400
    
    response = chatbot_service.get_answer(user_query)
    return jsonify({"response": response})

# Run the server
if __name__ == '__main__':
    app.run(debug=True)
