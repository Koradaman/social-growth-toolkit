
import csv
import os
from datetime import date

FILE = "followers.csv"

def record_followers():
    platform = input("Platform (Instagram/TikTok/Facebook/YouTube): ").strip()
    username = input("Username: ").strip()

    try:
        followers = int(input("Current followers: "))
        if followers < 0:
            print("Followers cannot be negative.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    previous = None

    if os.path.exists(FILE):
        with open(FILE, "r", newline="") as f:
            rows = list(csv.DictReader(f))

        matching = [
            row for row in rows
            if row["platform"].lower() == platform.lower()
            and row["username"].lower() == username.lower()
        ]

        if matching:
            previous = int(matching[-1]["followers"])

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)

        if f.tell() == 0:
            writer.writerow(["date", "platform", "username", "followers"])

        writer.writerow([
            date.today().isoformat(),
            platform,
            username,
            followers
        ])

    print("\n--- GROWTH REPORT ---")
    print("Platform:", platform)
    print("Username:", username)
    print("Current followers:", followers)

    if previous is not None:
        change = followers - previous
        print("Previous followers:", previous)
        print("Growth:", change)

        if change > 0:
            print("Great! Your audience is growing!")
        elif change < 0:
            print("Your follower count decreased.")
        else:
            print("Your follower count stayed the same.")
    else:
        print("First record saved. Check again later!")

record_followers()
