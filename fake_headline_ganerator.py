import random

subjects = [
    "shahrukh khan",
    "virat kohli",
    "nirmala sitharaman",
    "A mumbai cat", 
    "A group of monkeys",
    "prime minister modi ji",
    "Auto rickshaw driver from delhi"
]

actions = [
    "lanunches",
    "cancals",
    "dancers with",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
  "at red fort",
  "mumbai local train",
  "A plate of samosa",
  "inside parliament",
  "at ganga ghat",
  "during IPL match",
  "at india gate" 
]

#3 start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing}"
    print("\n" + headline)

    user_input = input("\nDO you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break

    # print goodbye message
    print("\nThanks for using the fake News headline Generator.have a fun day")