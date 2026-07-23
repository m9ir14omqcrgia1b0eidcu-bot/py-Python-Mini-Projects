# Rule Based Python AI ChatBot Project

import datetime, time

presenthour = datetime.datetime.now().hour
if 0<=presenthour<5:
    print("Its a early morning")
if 5<=presenthour<=11:
    print("Good morning")
if 12<=presenthour<17:
    print("Good Afternoon")
if 17<=presenthour<20:
    print("Good Evening")
else:
    print("Good Night")

print("WeLcome!... To Your ChatBot")
print("You can ask me basic question, Type 'bye' to exit from the ChatBot")

name = input("\nIf you want to give a name to your ChatBot Type -(Y / N) -> ")

if name.upper() =="Y":
    name_2 = input("Giveing name to ChatBot -> ")
    print(f"\nFrom now the ChatBot name is {name_2}")
else:
    print(f"No update so the name will : ChatBot\n")

responses = {
    "hello" :"Hey... welcome , How can i Help you ",
    "how are you" : "I'm doing great",
    "who are you" : "I am Smart AI ChatBot",
    "i am feeling low motivate me" : "Consistency beats talent.\nEven 1 hour daily compounds into greatness.",
    "crack some joke" :"Why don't programmers like nature? Because it has too many bugs! 🐛",
    "what is python" : "Python is a simple, powerful, and versatile programming language used for everything from web development to data science and AI."
}

def getresponse(userquestion):
    for reply in responses: # reply is key 
        if reply in userquestion:
            return responses[reply]
    return "Sorry the information is not avaiable , i am learning "

while True:
    user_input = input("Please ask you question : ").lower()
    
    if user_input == "":
        print("No input detected... waiting 3 seconds")
        time.sleep(3) 
        continue

    bot_reply = getresponse(user_input)
    print("Bot response :",bot_reply)

    if user_input == "bye":
        print("ChatBot: Goodbye! Have a great day!")
        print("I hope I gave answers to all your questions. If not, then I am sorry—I am still in the learning process.")
        break



