import pandas as pd
import random

data = []
for i in range(1000):
    amt = random.randint(100, 50000)
    is_new = random.choice([0, 1])
    
    # Ab 50% chance hai ki agar amount > 40k aur new receiver ho, toh fraud ho
    if amt > 40000 and is_new == 1:
        is_fraud = 1
    else:
        is_fraud = 0
        
    data.append([amt, random.randint(0, 23), is_new, is_fraud])

df = pd.DataFrame(data, columns=['Amount', 'Hour', 'IsNewReceiver', 'IsFraud'])
df.to_csv("upi_data.csv", index=False)
print(f"Data generated! Fraud count: {df['IsFraud'].sum()}")