import pandas as pd

df = pd.read_csv("Big_Dance_CSV.csv")

# Add a new column 'Upset' and initialize it with False
df['Upset'] = False

# Check if Seed1 < Seed2 and Score1 < Score2
df['Upset'] = (df['Seed1'] < df['Seed2']) & (df['Score1'] < df['Score2'])

df.to_csv("marchmadnessprocessed.csv", index=False)

print(df)
