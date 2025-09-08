# train_model.py

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import joblib
import os

# Create output directory
os.makedirs('models', exist_ok=True)

# Load data
df = pd.read_csv('data/PCOS_extended_dataset.csv')

# Rename columns to remove extra spaces
df.columns = df.columns.str.strip()

# Remove duplicate unnamed columns if present
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

# Target
df['PCOS'] = df['PCOS (Y/N)']
df.drop(['PCOS (Y/N)', 'Sl. No', 'Patient File No.'], axis=1, inplace=True, errors='ignore')

# Convert Yes/No fields to 1/0
for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = df[col].astype(str).str.strip()
        if df[col].nunique() == 2 and set(df[col].unique()) <= {'Y', 'N'}:
            df[col] = df[col].map({'Y': 1, 'N': 0})
        else:
            df[col] = LabelEncoder().fit_transform(df[col])

# Define general (self-check) features
general_features = ['Age (yrs)', 'Weight (Kg)', 'Height(Cm)', 'BMI',
                    'Weight gain(Y/N)', 'hair growth(Y/N)', 'Skin darkening (Y/N)',
                    'Hair loss(Y/N)', 'Pimples(Y/N)', 'Fast food (Y/N)',
                    'Reg.Exercise(Y/N)', 'Marraige Status (Yrs)', 'Pregnant(Y/N)',
                    'Cycle(R/I)', 'Cycle length(days)']

# Full features (excluding target)
full_features = df.drop(['PCOS'], axis=1).columns.tolist()

# Split data
X_full = df[full_features]
X_light = df[general_features]
y = df['PCOS']

# Train-Test split
Xf_train, Xf_test, yf_train, yf_test = train_test_split(X_full, y, test_size=0.2, random_state=42)
Xl_train, Xl_test, yl_train, yl_test = train_test_split(X_light, y, test_size=0.2, random_state=42)

# Model for full fields
model_full = RandomForestClassifier(n_estimators=100, random_state=42)
model_full.fit(Xf_train, yf_train)
yf_pred = model_full.predict(Xf_test)
print("Full Model Accuracy:", accuracy_score(yf_test, yf_pred))

# Model for general fields
model_light = RandomForestClassifier(n_estimators=100, random_state=42)
model_light.fit(Xl_train, yl_train)
yl_pred = model_light.predict(Xl_test)
print("Light Model Accuracy:", accuracy_score(yl_test, yl_pred))

# Save models and feature lists
joblib.dump(model_full, 'models/pcod_model_full.pkl')
joblib.dump(model_light, 'models/pcod_model_light.pkl')
joblib.dump(full_features, 'models/full_features.pkl')
joblib.dump(general_features, 'models/light_features.pkl')