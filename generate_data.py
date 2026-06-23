import pandas as pd
import numpy as np

def generate_transactions(n=1000, fraud_ratio=0.02, random_state=42):
    np.random.seed(random_state)

    # Normal transactions
    times = np.random.randint(0, 86400, n)   # seconds in a day
    amounts = np.random.exponential(scale=50, size=n)  # most amounts small

    # Fraudulent transactions (bigger amounts, odd times)
    fraud_count = int(n * fraud_ratio)
    fraud_times = np.random.randint(0, 86400, fraud_count)
    fraud_amounts = np.random.uniform(500, 2000, fraud_count)

    # Build DataFrame
    df = pd.DataFrame({
        "Time": np.concatenate([times, fraud_times]),
        "Amount": np.concatenate([amounts, fraud_amounts]),
        "Label": ["Normal"] * n + ["Fraud"] * fraud_count
    })

    # Shuffle rows
    df = df.sample(frac=1, random_state=random_state).reset_index(drop=True)

    return df

if __name__ == "__main__":
    df = generate_transactions(n=1000, fraud_ratio=0.03)
    df.to_csv("data/transactions.csv", index=False)
    print("✅ Dummy dataset generated and saved to data/transactions.csv")
