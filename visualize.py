import json
import matplotlib.pyplot as plt
from collections import Counter

# Load analysis results
with open("analysis.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Decide which key to use (backend may return "analysis" or "sample_analysis")
comments = data.get("analysis") or data.get("sample_analysis") or []

if not comments:
    print("No comments found in analysis.json")
    exit()

# Count sentiments
sentiments = [c["sentiment"] for c in comments if "sentiment" in c]
sentiment_counts = Counter(sentiments)

print("Sentiment counts:", sentiment_counts)

# --- Pie Chart ---
plt.figure(figsize=(6, 6))
plt.pie(
    sentiment_counts.values(),
    labels=sentiment_counts.keys(),
    autopct='%1.1f%%',
    startangle=90,
    shadow=True
)
plt.title("Sentiment Distribution")
plt.savefig("sentiment_pie.png")
plt.close()

# --- Bar Chart ---
plt.figure(figsize=(8, 5))
plt.bar(sentiment_counts.keys(), sentiment_counts.values(), color=["green", "blue", "red"])
plt.xlabel("Sentiment")
plt.ylabel("Number of Comments")
plt.title("Sentiment Count")
plt.savefig("sentiment_bar.png")
plt.close()

print("✅ Charts saved: sentiment_pie.png and sentiment_bar.png")
