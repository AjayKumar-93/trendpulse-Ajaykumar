# 📊 TrendPulse — What's Actually Trending Right Now

TrendPulse is a complete data pipeline project that collects trending stories from HackerNews, processes the data, analyzes it, and visualizes insights using Python.

---

## 🚀 Project Workflow

Data Collection → Data Cleaning → Data Analysis → Data Visualization

---

## 📁 Project Structure

trendpulse-project/
│
├── task1_data_collection.py      # Fetch data from HackerNews API
├── task2_data_processing.py      # Clean raw JSON data
├── task3_analysis.py             # Data analysis using Pandas & NumPy
├── task4_visualization.py        # Create charts using Matplotlib
│
├── data/
│   ├── trends_YYYYMMDD.json      # Raw collected data
│   ├── trends_clean.csv          # Cleaned dataset
│   └── trends_analysed.csv       # Final analysed dataset
│
├── outputs/
│   ├── chart1_top_posts.png
│   ├── chart2_subreddits.png
│   ├── chart3_scatter.png
│   └── dashboard.png
│
└── README.md

---

## 🧠 Features

### Task 1 — Data Collection
- Fetches top stories from HackerNews API
- Collects up to 500 story IDs
- Categorizes posts into:
  - Technology
  - World News
  - Sports
  - Science
  - Entertainment
- Saves data as JSON file

---

### Task 2 — Data Cleaning
- Removes duplicate posts
- Handles missing values
- Converts data types properly
- Removes low-score posts
- Saves cleaned data as CSV

---

### Task 3 — Data Analysis
- Uses Pandas & NumPy for analysis
- Computes:
  - Mean, median, standard deviation
  - Max and min scores
- Finds:
  - Most active subreddit
  - Most commented post
- Adds new features:
  - Engagement score (comments / score)
  - Popularity flag (score > average)

---

### Task 4 — Visualization
- Creates charts using Matplotlib:
  - Top 10 posts by score (bar chart)
  - Posts per subreddit (bar chart)
  - Score vs comments (scatter plot)
- Builds a dashboard combining all charts

---

## 🛠️ Technologies Used

- Python
- Requests
- Pandas
- NumPy
- Matplotlib
- Git & GitHub

---

## ▶️ How to Run

pip install requests pandas numpy matplotlib

Run in order:

python task1_data_collection.py
python task2_data_processing.py
python task3_analysis.py
python task4_visualization.py

---

## 📊 Output Files

After running all tasks:

- data/trends_clean.csv
- data/trends_analysed.csv
- outputs/chart1_top_posts.png
- outputs/chart2_subreddits.png
- outputs/chart3_scatter.png
- outputs/dashboard.png

---

## 🎯 Learning Outcomes

- Working with real-world APIs
- Data collection and handling JSON
- Data cleaning and preprocessing
- Exploratory data analysis
- Data visualization using charts
- Building a complete data pipeline

---

## 👨‍💻 Author

Ajay Kumar  
TrendPulse Project — Data Engineering Practice

---

## 📌 Note

This project is for learning purposes and demonstrates a complete end-to-end data workflow using Python.
