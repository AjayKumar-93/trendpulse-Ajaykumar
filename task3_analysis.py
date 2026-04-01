import pandas as pd
import numpy as np
import os

# Step 1: Load and Explore Data

file_path = "data/trends_clean.csv"

# check file exists
if not os.path.exists(file_path):
    print("CSV file not found. Run Task 2 first.")
    exit()

# load data
df = pd.read_csv(file_path)

# print shape
print(f"Loaded data: {df.shape}")

# first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# average score and comments
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"\nAverage score   : {int(avg_score)}")
print(f"Average comments: {int(avg_comments)}")

# Step 2: NumPy Analysis

scores = df["score"].values
comments = df["num_comments"].values

print("\n--- NumPy Stats ---")

# mean, median, std
print("Mean score   :", int(np.mean(scores)))
print("Median score :", int(np.median(scores)))
print("Std deviation:", int(np.std(scores)))

# max and min
print("Max score    :", int(np.max(scores)))
print("Min score    :", int(np.min(scores)))

# subreddit with most posts
top_subreddit = df["subreddit"].value_counts().idxmax()
top_count = df["subreddit"].value_counts().max()

print(f"\nMost posts from: {top_subreddit} ({top_count} posts)")

# post with most comments
max_comment_index = np.argmax(comments)
top_post_title = df.iloc[max_comment_index]["title"]
top_post_comments = comments[max_comment_index]

print(f"\nMost commented post: \"{top_post_title}\" — {top_post_comments} comments")

# Step 3: Add New Columns

# engagement = num_comments / (score + 1)
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# is_popular = score > average score
df["is_popular"] = df["score"] > avg_score

# Step 4: Save to CSV

output_path = "data/trends_analysed.csv"

df.to_csv(output_path, index=False)

print(f"\nSaved to {output_path}")