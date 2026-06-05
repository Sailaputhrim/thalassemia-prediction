import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score
import joblib

# Load the dataset
try:
    df = pd.read_csv('alphanorm_imputed_balanced.csv')
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("Error: 'alphanorm_imputed_balanced.csv' not found. Please ensure the file is in the same directory.")
    exit()

# Drop the 'Unnamed: 0' column if it exists, as it's an index column.
if 'Unnamed: 0' in df.columns:
    df = df.drop('Unnamed: 0', axis=1)

# Separate features (X) and target (y).
# The 'phenotype' column is the target variable.
X = df.drop('phenotype', axis=1)
y = df['phenotype']

print("\nOriginal features:")
print(X.columns.tolist())
print("\nTarget variable:", y.name)

# Identify categorical columns for preprocessing
categorical_cols = X.select_dtypes(include=['object']).columns
numeric_cols = X.select_dtypes(include=['number']).columns

# Create a preprocessing pipeline for both numerical and categorical features
preprocessor = ColumnTransformer(
    transformers=[
        ('onehot', OneHotEncoder(handle_unknown='ignore'), categorical_cols)
    ],
    remainder='passthrough'
)

# Create the full pipeline with the preprocessor and the Random Forest model
pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(random_state=42))
])

# Use GridSearchCV to find the best hyperparameters for the model
param_grid = {
    'classifier__n_estimators': [100, 200],
    'classifier__max_depth': [10, 20, None],
}

grid_search = GridSearchCV(pipeline, param_grid, cv=5, scoring='accuracy', n_jobs=-1)
grid_search.fit(X, y)

print(f"\nBest hyperparameters found: {grid_search.best_params_}")
print(f"Best cross-validation accuracy: {grid_search.best_score_:.4f}")

# The best model is automatically selected and available via `best_estimator_`
best_model = grid_search.best_estimator_

# Make predictions on the entire dataset and evaluate the final model
y_pred = best_model.predict(X)
accuracy = accuracy_score(y, y_pred)
print(f"Final model accuracy on full dataset: {accuracy:.4f}")

# Save the entire pipeline (including the preprocessor and the best model)
joblib.dump(best_model, 'thalassemia_model.pkl')
print("\nNew, improved model saved as 'thalassemia_model.pkl'.")
