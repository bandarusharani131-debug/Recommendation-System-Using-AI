# Simple Recommendation System

print("=== Simple Recommendation System ===")

print("\nChoose your favorite category:")
print("1. Movies")
print("2. Books")
print("3. Music")
print("4. Sports")

choice = input("\nEnter your choice (Movies/Books/Music/Sports): ").lower()

if choice == "movies":
    print("\nRecommended Movies:")
    print("1. Inception")
    print("2. Interstellar")
    print("3. The Dark Knight")
    print("4. Avengers: Endgame")

elif choice == "books":
    print("\nRecommended Books:")
    print("1. Atomic Habits")
    print("2. The Alchemist")
    print("3. Rich Dad Poor Dad")
    print("4. Ikigai")

elif choice == "music":
    print("\nRecommended Music:")
    print("1. Blinding Lights")
    print("2. Shape of You")
    print("3. Believer")
    print("4. Perfect")

elif choice == "sports":
    print("\nRecommended Sports:")
    print("1. Cricket")
    print("2. Football")
    print("3. Badminton")
    print("4. Basketball")

else:
    print("\nInvalid choice! Please run the program again.")