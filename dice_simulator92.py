import random
while True:
    print("🎲", random.randint(1, 6))
    if input("Roll again? (y/n): ").lower() != 'y':
        break