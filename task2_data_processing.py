import pandas as pd
import os
import json

# Step 1: Load JSON file

file_path = "data/trends_20260401.json"  # change date if needed

print("Starting Task 2...")

# check file exists
if not os.path.exists(file_path):
    print("JSON file not found. Run Task 1 first.")
    exit()

print("Loading JSON file...")

# FIX: load JSON safely (avoids pandas stuck issue)
with open(file_path, "r", encoding="utf-8") as f:
    data = json.load(f)

df = pd.DataFrame(data)

print(f"Loaded {len(df)} posts from {file_path}")

# Step 2: Clean the data

# Remove duplicates
df = df.drop_duplicates(subset="post_id")
print(f"After removing duplicates: {len(df)}")

# Remove missing values
df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# Convert data types safely
df["score"] = pd.to_numeric(df["score"], errors="coerce")
df["num_comments"] = pd.to_numeric(df["num_comments"], errors="coerce")

# Drop rows where conversion failed
df = df.dropna(subset=["score", "num_comments"])

df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# Remove low quality posts
df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# Clean title whitespace
df["title"] = df["title"].astype(str).str.strip()

# Step 3: Save as CSV

output_path = "data/trends_clean.csv"

df.to_csv(output_path, index=False)

print(f"\nSaved {len(df)} rows to {output_path}")

# Summary

print("\nPosts per subreddit:")
print(df["subreddit"].value_counts())