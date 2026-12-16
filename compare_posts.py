print("==========================")
print("     POST COMPARISON")
print("==========================")

post1 = input("Enter first post name: ")
views1 = int(input("First post views: "))
likes1 = int(input("First post likes: "))

post2 = input("\nEnter second post name: ")
views2 = int(input("Second post views: "))
likes2 = int(input("Second post likes: "))

print("\n======= RESULTS =======")
print(post1, "- Views:", views1, "Likes:", likes1)
print(post2, "- Views:", views2, "Likes:", likes2)

if views1 > views2:
    print("\n", post1, "got more views.")
elif views2 > views1:
    print("\n", post2, "got more views.")
else:
    print("\nBoth posts got equal views.")

if likes1 > likes2:
    print(post1, "got more likes.")
elif likes2 > likes1:
    print(post2, "got more likes.")
else:
    print("Both posts got equal likes.")

