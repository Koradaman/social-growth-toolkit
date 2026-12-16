
import csv
import os

print("==============================")
print("   ADVANCED SOCIAL ANALYTICS")
print("==============================")

FILE = "posts.csv"

if not os.path.exists(FILE):
    print("No post records found.")
    print("Run post_tracker.py first.")
    raise SystemExit

total_views = 0
total_likes = 0
total_comments = 0
total_shares = 0
post_count = 0

with open(FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total_views += int(row["views"])
        total_likes += int(row["likes"])
        total_comments += int(row["comments"])
        total_shares += int(row["shares"])
        post_count += 1

print("\n========== REPORT ==========")
print("Total posts:", post_count)
print("Total views:", total_views)
print("Total likes:", total_likes)
print("Total comments:", total_comments)
print("Total shares:", total_shares)

interactions = total_likes + total_comments + total_shares

if total_views > 0:
    rate = interactions / total_views * 100
    print("Overall engagement:", round(rate, 2), "%")
else:
    print("Overall engagement: 0%")

print("\nAnalytics report completed!")
