import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import joblib
import os


# ==============================
# STEP 0: CREATE DATASET (if not exists)
# ==============================

def create_sample_data(file_path):
    if not os.path.exists(file_path):
        print("📁 data.csv not found. Creating sample dataset...")

        data = {
            "Age": [25, 30, 35, None, 40],
            "Salary": [50000, 60000, None, 80000, 90000],
            "Department": ["HR", "IT", "Finance", "IT", None],
            "Target": [1, 0, 1, 0, 1]
        }

        df = pd.DataFrame(data)
        df.to_csv(file_path, index=False)

        print("✅ Sample data.csv created!\n")
    else:
        print("📁 data.csv already exists.\n")


# ==============================
# STEP 1: EXTRACT
# ==============================

def extract_data(file_path):
    print("📥 Extracting data...")
    df = pd.read_csv(file_path)
    print("✅ Data Loaded Successfully!\n")
    return df


# ==============================
# STEP 2: TRANSFORM
# ==============================

def transform_data(df):
    print("🔄 Transforming data...")

    # Separate features and target
    target_column = df.columns[-1]
    X = df.drop(columns=[target_column])
    y = df[target_column]

    # Identify column types
    num_cols = X.select_dtypes(include=['int64', 'float64']).columns
    cat_cols = X.select_dtypes(include=['object']).columns

    # Numerical Pipeline
    num_pipeline = Pipeline([
        ('imputer', SimpleImputer(strategy='mean')),
        ('scaler', StandardScaler())
    ])

    # Categorical Pipeline
    cat_pipeline = Pipeline([
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('encoder', OneHotEncoder(handle_unknown='ignore'))
    ])

    # Combine pipelines
    preprocessor = ColumnTransformer([
        ('num', num_pipeline, num_cols),
        ('cat', cat_pipeline, cat_cols)
    ])

    # Apply transformations
    X_processed = preprocessor.fit_transform(X)

    print("✅ Transformation Complete!\n")
    return X_processed, y, preprocessor


# ==============================
# STEP 3: LOAD
# ==============================

def load_data(X, y):
    print("💾 Saving processed data...")

    np.save("X_processed.npy", X)
    np.save("y.npy", y)

    print("✅ Data Saved Successfully!\n")


# ==============================
# MAIN PIPELINE
# ==============================

def run_pipeline(file_path="data.csv"):

    # Step 0: Ensure dataset exists
    create_sample_data(file_path)

    # Step 1: Extract
    df = extract_data(file_path)

    # Step 2: Transform
    X, y, preprocessor = transform_data(df)

    # Step 3: Load
    load_data(X, y)

    # Save pipeline
    joblib.dump(preprocessor, "preprocessor.pkl")

    print("🎉 ETL Pipeline Completed Successfully!")


# ==============================
# RUN SCRIPT
# ==============================

if __name__ == "__main__":
    run_pipeline()
