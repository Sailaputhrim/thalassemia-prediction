# ... existing code ...

@prediction_bp.route('/explain', methods=['POST'])
def explain_prediction():
    data = request.get_json()
    required_features = ['feature1', 'feature2', 'feature3', 'feature4']

    if not all(feature in data for feature in required_features):
        return jsonify({"error": "Missing input features"}), 400

    try:
        shap_values = ml_service.get_shap_values(data)
        
        # Combine SHAP values with feature names to send to frontend
        explanation = dict(zip(ml_service.features, shap_values))
        return jsonify({"explanation": explanation})
    except Exception as e:
        return jsonify({"error": str(e)}), 500