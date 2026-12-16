print("================================")
print("      FOLLOWER GROWTH ASSISTANT")
print("================================")

username = input("Enter your username: ")
platform = input("Enter platform: ")

print("\nWelcome,", username)
print("Platform:", platform)

print("\nCONTENT GROWTH PLAN")
print("-------------------")

tips = [
    "Post useful content consistently.",
    "Use an interesting opening hook.",
    "Create videos that solve a problem.",
    "Use relevant hashtags.",
    "Reply to genuine comments.",
    "Study which posts perform best.",
    "Give viewers a reason to follow."
]

for number, tip in enumerate(tips, 1):
    print(str(number) + ". " + tip)

print("\nYour growth journey starts now!")
