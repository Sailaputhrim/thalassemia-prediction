import shap

class MLService:
    # ... existing code ...
    def get_shap_values(self, input_data):
        df = pd.DataFrame([input_data], columns=self.features)
        
        # Use TreeExplainer for tree-based models
        explainer = shap.TreeExplainer(self.model)
        
        # Calculate SHAP values for the single instance
        shap_values = explainer.shap_values(df.iloc[0])
        
        # For a binary classification model, SHAP values are for each class.
        # We'll return the values for the 'positive' class (index 1)
        return shap_values[1].tolist()