import pandas as pd
import matplotlib.pyplot as plt

# 1. open the file
df = pd.read_csv("reels.csv", thousands=",")

# 2. clean the data
df["date"] = pd.to_datetime(df["date"], format="%d/%m/%y")
df["topic"] = df["topic"].str.strip().str.lower()

# turn minutes:seconds into seconds
parts = df["length"].str.split(":", expand=True).astype(int)
df["length_sec"] = parts[0] * 60 + parts[1]

# 3. top 5 reels
top5 = df.sort_values("views", ascending=False).head(5)
print("Number of reels:", len(df))
print(top5[["title", "views", "length_sec", "topic"]])

# 4. group topics with fewer than 3 reels as "other"
counts = df["topic"].value_counts()
rare = counts[counts < 3].index
df["topic_group"] = df["topic"].replace(list(rare), "other")

summary = df.groupby("topic_group")["views"].agg(["median", "count"])
summary = summary.sort_values("median")
print(summary)

# 5. chart: views by topic
plt.figure()
labels = [f"{t} ({n})" for t, n in zip(summary.index, summary["count"])]
plt.barh(labels, summary["median"])
plt.title("Typical views by topic (number of reels)")
plt.xlabel("Median views")
plt.tight_layout()
plt.savefig("views_by_topic.png")

# 6. chart: length vs views
plt.figure()
plt.scatter(df["length_sec"], df["views"])
plt.xscale("log")
plt.yscale("log")
plt.title("Reel length and views")
plt.xlabel("Length (seconds, log scale)")
plt.ylabel("Views (log scale)")
plt.tight_layout()
plt.savefig("length_vs_views.png")

# show both charts
plt.show()