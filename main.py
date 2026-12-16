print("==============================")
print("     SOCIAL GROWTH TOOLKIT")
print("==============================")

def calculate_engagement(followers, likes, comments):
    if followers <= 0:
        print("Followers must be greater than zero.")
        return

    engagement = ((likes + comments) / followers) * 100

    print("\n----- ANALYTICS REPORT -----")
    print("Followers:", followers)
    print("Likes:", likes)
    print("Comments:", comments)
    print("Engagement rate:", round(engagement, 2), "%")


platform = input("Enter platform: ")
followers = int(input("Number of followers: "))
likes = int(input("Number of likes: "))
comments = int(input("Number of comments: "))

print("\nPlatform:", platform)
calculate_engagement(followers, likes, comments)

print("\nThank you for using our toolkit!")
