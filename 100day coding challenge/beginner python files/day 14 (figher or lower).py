import random

from higher_lower_data import data
choice = random.sample(data, k=2)
a = choice[0]
print(f"{a['name']}, {a['description']}, from {a['country']}")
b = choice[1]
print(f"{b['name']}, {b['description']}, from {b['country']}")
used_profiles = []
used_profiles.extend([a, b])
score = 0
winner = []
u_choice = input("Who has more followers? Type  'A' OR 'B' ").lower()
if ((u_choice == "a" and a['follower_count'] > b['follower_count'])
        or(u_choice == "b" and b['follower_count'] > a['follower_count'])):
    score += 1
    print(f"You're right! Current score: {score}")
    winner.append(a if u_choice == "a" else b)
else:
    print(f"Sorry that's wrong. Final Score: {score}")

used_profiles = [a, b]
winner = [a if u_choice == "a" else b]
score = 1

while True:
    remaining_choices = [item for item in data if item not in used_profiles]
    if not remaining_choices:
        print("No more profiles to compare. Final Score:", score)
        break

    choice1 = random.choice(remaining_choices)
    print(f"Compare A: {winner[0]['name']}, {winner[0]['description']}, from {winner[0]['country']}")
    print(f"Compare B: {choice1['name']}, {choice1['description']}, from {choice1['country']}")

    u_choice = input("Who has more followers? Type 'A' OR 'B': ").lower()
    if (u_choice == "a" and winner[0]['follower_count'] > choice1['follower_count']) or \
       (u_choice == "b" and choice1['follower_count'] > winner[0]['follower_count']):
        score += 1
        print(f"You're right! Current score: {score}")
        winner = [winner[0] if u_choice == "a" else choice1]
        used_profiles.append(choice1)
    else:
        print(f"Sorry that's wrong. Final Score: {score}")
        break









