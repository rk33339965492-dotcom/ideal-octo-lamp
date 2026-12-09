import  datetime
import  time
name=input("swagat hai , Please enter your name")
presentHour=datetime.datetime.now().hour
if 5<= presentHour >=11:
    print("Good Morning :",name)
elif 11<= presentHour >=17:
    print("Good Evening :",name)
elif 17<= presentHour >=20:
    print("Good Evening :",name)
else:
    print("Good Morning :",name)
    
print("namste!welcome to your chatbot ")
print("you can ask me basic question and type 'bye' to exit from the bot  ")
#chatbot memory creation 
responeses={
    "hello":"Hi ,Welcome How can I help you",
    "How are you":" I am fine. thank you",
    "motivate me":"keep going. Every bug of your project makes better deveploer",
    "happy":"Great to hear that ",
    "who are you":"I am smart Ai chatbot",
    "funcation":" A funcation is a block of code in python ",
    "python":"python is hihg level programmingt like java"
}
def getresponesesOfBot(uers_question):
    user_question=uers_question.lower()
    for eachkey in responeses:
        if eachkey in uers_question:
            return responeses[eachkey]
    return " I am not able to tell that.yet  mai jald hi sikh luga"
#Take uers input 
while True:
    user_input=input("Please ask your question")
    relpy=getresponesesOfBot(user_input) 
    print("BOt Responeses :",relpy)
    if "bye" in user_input.lower():
        break
