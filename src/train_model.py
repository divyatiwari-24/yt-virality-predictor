import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

def load_and_preprocess_data(file_path: str):
    """Loads engineered dataset, cleans extreme zeroes, and applies log transformation."""
    df = pd.read_csv(file_path)
    
    # Drop rows where views are 0 to avoid log(0) errors
    df = df[df['views'] > 0].copy()
    
    # Apply Log Transformation to normalize the distribution of views
    df['log_views'] = np.log10(df['views'])
    
    return df

def train_virality_predictor(df: pd.DataFrame):
    """Splits data, fits a Linear Regression model, and prints performance insights."""
    # Define our feature matrix (X) and target array (y)
    feature_cols = ['title_length', 'is_question', 'all_caps_ratio', 'thumbnail_brightness', 'face_count']
    X = df[feature_cols]
    y = df['log_views']
    
    # Split into 80% Training and 20% Testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Initialize and fit the model
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Evaluate model predictions
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print("\n================ MODEL PERFORMANCE ================")
    print(f"Mean Squared Error (MSE): {mse:.4f}")
    print(f"R-squared Score (Variance Explained): {r2:.4f}")
    print("===================================================\n")
    
    # Print the calculated Weights (Coefficients)
    print("============= INTERPRETING THE ALGORITHM =============")
    print(f"Baseline Constant (Intercept): {model.interceptShort = model.intercept_:.2f}")
    
    for col, coef in zip(feature_cols, model.coef_):
        print(f"-> Feature '{col}': Weight = {coef:+.4f}")
    print("======================================================")
    
    return model

if __name__ == "__main__":
    data_path = "data/youtube_features.csv"
    
    if not os.path.exists(data_path):
        raise FileNotFoundError("Missing features table! Run 'python src/feature_engineering.py' first.")
        
    processed_df = load_and_preprocess_data(data_path)
    trained_model = train_virality_predictor(processed_df)