import csv
import os
from datetime import date

FILE = "posts.csv"

print("==============================")
print("   SOCIAL POST TRACKER")
print("==============================")

platform = input("Platform: ").strip()
post_name = input("Post description: ").strip()

try:
    views = int(input("Number of views: "))
    likes = int(input("Number of likes: "))
    comments = int(input("Number of comments: "))
    shares = int(input("Number of shares: "))

    if min(views, likes, comments, shares) < 0:
        raise ValueError

    if views == 0 and likes + comments + shares > 0:
        raise ValueError

except ValueError:
    print("Please enter valid non-negative numbers.")
    raise SystemExit

engagement = 0
if views > 0:
    engagement = ((likes + comments + shares) / views) * 100

file_exists = os.path.exists(FILE)

with open(FILE, "a", newline="") as file:
    writer = csv.writer(file)

    if not file_exists or os.path.getsize(FILE) == 0:
        writer.writerow([
            "date", "platform", "post",
            "views", "likes", "comments",
            "shares", "engagement_rate"
        ])

    writer.writerow([
        date.today(), platform, post_name,
        views, likes, comments, shares,
        round(engagement, 2)
    ])

print("\n======= POST REPORT =======")
print("Platform:", platform)
print("Post:", post_name)
print("Views:", views)
print("Likes:", likes)
print("Comments:", comments)
print("Shares:", shares)
print("Engagement rate:", round(engagement, 2), "%")
print("\nYour post statistics have been saved!")
