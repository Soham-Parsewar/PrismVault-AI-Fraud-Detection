import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

class FraudDetector:
    def __init__(self):
        self.iso_forest = IsolationForest(contamination=0.03, random_state=42)
        self.classifier = RandomForestClassifier(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False

    def prepare_features(self, df):
        # Feature Engineering: Time of day and Transaction Velocity
        df = df.copy()
        df['Hour'] = (df['Time'] // 3600) % 24
        # Calculate Rolling average amount (Simulating behavioral analysis)
        df['Amount_Norm'] = self.scaler.fit_transform(df[['Amount']])
        return df

    def train(self, df):
        X = self.prepare_features(df)[["Amount", "Hour", "Amount_Norm"]]
        
        # Unsupervised learning (Anomaly Detection)
        self.iso_forest.fit(X)
        
        # Supervised learning (If labels exist)
        if "Label" in df.columns:
            y = df["Label"].map({"Normal": 0, "Fraud": 1})
            self.classifier.fit(X, y)
            self.is_trained = True

    def predict(self, df):
        X_feat = self.prepare_features(df)
        X = X_feat[["Amount", "Hour", "Amount_Norm"]]
        
        # Logic 1: Anomaly Score
        df["anomaly_score"] = self.iso_forest.decision_function(X)
        
        # Logic 2: Probability (Supervised)
        if self.is_trained:
            df["fraud_probability"] = self.classifier.predict_proba(X)[:, 1]
            # Final Decision: High probability OR extreme anomaly
            df["is_fraud"] = np.where((df["fraud_probability"] > 0.5) | (df["anomaly_score"] < -0.15), "Fraud", "Normal")
        else:
            predictions = self.iso_forest.predict(X)
            df["is_fraud"] = ["Fraud" if x == -1 else "Normal" for x in predictions]
            
        return df