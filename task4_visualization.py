import pandas as pd
import matplotlib.pyplot as plt
import os

# Step 1: Load data & setup

file_path = "data/trends_analysed.csv"

if not os.path.exists(file_path):
    print("CSV file not found. Run Task 3 first.")
    exit()

df = pd.read_csv(file_path)

# create outputs folder
if not os.path.exists("outputs"):
    os.makedirs("outputs")

# Chart 1: Top 10 Posts by Score

# get top 10 posts
top_posts = df.sort_values(by="score", ascending=False).head(10)

# shorten long titles (max 50 chars)
top_posts["title"] = top_posts["title"].apply(lambda x: x[:50] + "..." if len(x) > 50 else x)

plt.figure()
plt.barh(top_posts["title"], top_posts["score"])
plt.xlabel("Score")
plt.ylabel("Post Title")
plt.title("Top 10 Posts by Score")
plt.gca().invert_yaxis()

plt.savefig("outputs/chart1_top_posts.png")
plt.close()

# Chart 2: Posts per Subreddit

sub_counts = df["subreddit"].value_counts()

plt.figure()
plt.bar(sub_counts.index, sub_counts.values)
plt.xlabel("Subreddit")
plt.ylabel("Number of Posts")
plt.title("Posts per Subreddit")

plt.savefig("outputs/chart2_subreddits.png")
plt.close()

# Chart 3: Score vs Comments

plt.figure()

# split popular and non-popular
popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

plt.scatter(popular["score"], popular["num_comments"], label="Popular")
plt.scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")

plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.title("Score vs Comments")
plt.legend()

plt.savefig("outputs/chart3_scatter.png")
plt.close()


# Bonus: Dashboard

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Chart 1 in dashboard
axes[0].barh(top_posts["title"], top_posts["score"])
axes[0].set_title("Top Posts")
axes[0].set_xlabel("Score")

# Chart 2 in dashboard
axes[1].bar(sub_counts.index, sub_counts.values)
axes[1].set_title("Subreddit Count")
axes[1].set_xlabel("Subreddit")

# Chart 3 in dashboard
axes[2].scatter(popular["score"], popular["num_comments"], label="Popular")
axes[2].scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")
axes[2].set_title("Score vs Comments")
axes[2].set_xlabel("Score")
axes[2].legend()

plt.suptitle("TrendPulse Dashboard")

plt.savefig("outputs/dashboard.png")
plt.close()


# Final message

print("Charts saved in 'outputs/' folder")