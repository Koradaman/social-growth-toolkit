
print("================================")
print("     SMART CONTENT PLANNER")
print("================================")

platform = input("Enter platform: ").strip().lower()
niche = input("What is your content niche? ").strip()
audience = input("Who is your target audience? ").strip()

ideas = [
    "Share 5 useful tips about your niche.",
    "Create a beginner's guide.",
    "Answer a common question.",
    "Share a mistake people should avoid.",
    "Show a step-by-step tutorial.",
    "Share your personal experience.",
    "Create a myth versus fact post."
]

captions = [
    f"Want to learn more about {niche}? Start here!",
    f"Here is something useful for everyone interested in {niche}.",
    f"Save this post if you want to improve your knowledge of {niche}!",
    f"Let's talk about {niche}. What do you think?"
]

hashtags = [
    "#" + niche.replace(" ", ""),
    "#LearnSomethingNew",
    "#ContentCreator",
    "#UsefulTips",
    "#SocialMedia"
]

print("\n========== YOUR CONTENT PLAN ==========")
print("Platform:", platform)
print("Niche:", niche)
print("Target audience:", audience)

print("\nCONTENT IDEAS:")
for number, idea in enumerate(ideas, 1):
    print(str(number) + ". " + idea)

print("\nCAPTION IDEAS:")
for number, caption in enumerate(captions, 1):
    print(str(number) + ". " + caption)

print("\nSUGGESTED HASHTAGS:")
print(" ".join(hashtags))

print("\nYour content plan is ready!")
