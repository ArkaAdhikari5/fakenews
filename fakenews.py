#1 import the random module
import random
#2 creat subject
subjects = [
 "shahrukh khan",
 "virat kholi",
 "nirmala sitaraman",
 "A mumbai cat",
 "A group of monkeys",
 "prime minister modi",
 "Auto rickshaw driver from delhi"
]
actions = [
  "launches",
  "cancels",
  "dances with",
  "eats",
  "declares war on",
  "orders",
  "celebrate"
]
place_of_thing = [
  "at red fort",
  "in mumbai local",
  "a plate of samosa",
  "inside parlisment",
  "at ganga ghat",
  "during ipl match",
  "at India gate"
]
#3 start the headline generation loop
while True:
  subject = random.choice(subjects)
  action = random.choice(actions)
  place_of_things = random.choice(place_of_thing)
  
  headline = f"BREAKING NEWS: {subject} {action} {place_of_things}"
  print("\n"+headline)
  user_input = input("\n Do you want another headline (yes/no): ").strip().lower()
  if user_input == "no":
    break

#print goodbye massage
print("\n Thanks for using fake news headline generator. Have a fun day")