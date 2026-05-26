
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("tn_2026_election_data.csv")

print("\n===== Tamil Nadu 2026 Election Analysis =====")
print(df.head())

print("\n===== Party-wise Vote Percentage =====")
print(df.groupby("Party")["Voting_Percentage"].mean())

print("\n===== Alliance-wise Seat Prediction =====")
print(df.groupby("Alliance")["Seats_Predicted"].sum())

# Charts
plt.figure(figsize=(10,6))
df.groupby("Party")["Voting_Percentage"].mean().plot(kind="bar")
plt.title("Average Voting Percentage")
plt.ylabel("Vote %")
plt.tight_layout()
plt.savefig("vote_percentage_chart.png")

print("Chart generated successfully.")
