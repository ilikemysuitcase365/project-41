import re, random
from colorama import Fore, init
init(autoreset=True)
destinations = {
    "beaches": ["Bali", "Maldives", "Hawaii"],
    "mountains": ["Switzerland", "Japan", "Canada"],
    "cities": ["New York", "Paris", "Tokyo"],
}
jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "What do you call fake spaghetti? An impasta.",
    "How does the moon cut his hair? Eclipse it.",
    "What do you call a can opener that doesn't work? A can't opener.",
]
advices = (
  "If you are feeling down. You can always do something that cheers you up like playing games or drawing! "
  "If you are sad always remember that you are strong."
)
def normalize_input(text):
  return re.sub(r"\s+", " ", text.strip().lower())
def recommend():
  print(Fore.CYAN + "Travelbot: I can recommend a destination based on your preferences. Would you like to go to a beach or the mountains or a city?")
  prefence = input(Fore.GREEN + "You: ")
  prefence = normalize_input(prefence)
  if prefence in destinations:
    suggestion = random.choice(destinations[prefence])
    print(Fore.CYAN + f"Travelbot: You should visit {suggestion}?")
    print(Fore.CYAN + "Travelbot: Do you like it?")
    answer = input(Fore.GREEN + "You: ").lower()
    if answer == "yes":
      print(Fore.CYAN + "Travelbot: Great! Have a nice trip!")
    elif answer == "no":
      print(Fore.CYAN + "Travelbot: Lets's try another.")
      recommend()
    else:
      print(Fore.CYAN + "Travelbot: I don't understand. Let's try again.")
      recommend()
  else:
    print(Fore.CYAN + "Travelbot: Sorry i don't have that type of destination.")
  show_help()
def packing_tips():
  print(Fore.CYAN + "Travelbot: Where to?")
  location = normalize_input(input(Fore.GREEN + "You: "))
  print(Fore.CYAN + "Travelbot: How many days?")
  days = int(input(Fore.GREEN + "You: "))
  print(Fore.GREEN + f"Travelbot: Packing tips for {location} for {days} days:")
  print(Fore.GREEN + "Travelbot: - Clothes")
  print(Fore.GREEN + "Travelbot: - Toothbrush")
  print(Fore.GREEN + "Travelbot: - Sunscreen")
  print(Fore.GREEN + "Travelbot: - Snacks")
def tell_jokes():
  print(Fore.CYAN + "Travelbot: Here's a joke for you:")
  print(Fore.GREEN + random.choice(jokes))
def show_help():
  print(Fore.MAGENTA + "\n i can:")
  print(Fore.MAGENTA + " - Recommend a destination(say recommendations")
  print(Fore.MAGENTA + " - Give you packing tips(say packing")
  print(Fore.MAGENTA + " - Tell you a joke(say joke)")
  print(Fore.MAGENTA + "- To give you advice(say advice)")
  print(Fore.MAGENTA + "  To exit (type exit or bye) to end.\n")
def chat():
  print(Fore.CYAN + "Travelbot: Hi! I'm your travel assistant. How can I help you today?")
  show_help()
  while True:
    user_input = input(Fore.GREEN + "You: ")
    user_input = normalize_input(user_input)
    if user_input == "recommendations":
      recommend()
    elif user_input == "packing":
      packing_tips()
    elif user_input == "joke":
      tell_jokes()
    elif user_input == "advice":
      advice()
    elif user_input in ["exit", "bye"]:
      print(Fore.CYAN + "Travelbot: Goodbye! Have a great day!")
      break
    else:
      print(Fore.CYAN + "Travelbot: Sorry, I didn't understand that.")
      show_help()
if __name__ == "__main__":
      chat() 