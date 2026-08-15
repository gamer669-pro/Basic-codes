#while statements done 

import random
from os import system
right=0
wrong=0
def addition():
    global right,wrong
    while True:
     number1 = random.randint(1, 10)
     number2 = random.randint(1, 10)
     answer = int(input(f"What is {number1} + {number2}? ")) 
     while answer != number1 + number2:
        print("wrong try again")
        wrong+=1
        answer = int(input(f"What is {number1} + {number2}? ")) 
     print("Correct!")
     right+=1
     again = input("Do you want to try another addition problem? (yes/no/restart game) ")
        
     if again.lower() == "yes":
        continue
     elif again.lower() == "no":
        print(f"Thanks for playing! YOU GOT {right} correct and {wrong} wrong")
        exit()
     elif again.lower() == "restart":
        break 
      
     
def substraction():
    global right,wrong
    while True:
     number1 = random.randint(10, 100)
     number2 = random.randint(1, 10)
     answer = int(input(f"What is {number1} - {number2}? ")) 
     while answer != number1 - number2:
        print("wrong!")
        wrong+=1
     
     print(f"Correct The correct answer is {number1 - number2}.")
     right+=1
     again = input(f"Do you want to try another subtraction problem? (yes/no/restart). YOU GOT {right} correct and {wrong} wrong ")
     if again.lower() == "yes":
        continue
     elif again.lower() == "restart":
        break 
     elif again.lower() == "no":
        print(f"Thanks for playing! YOU GOT {right} correct and {wrong} wrong")
        exit()
    

def division():
    global right,wrong
    while True:
     damn = random.randint(1, 10)
     number2 = random.randint(1, 10)
     number1 = damn * number2
     answer = int(input(f"What is {number1} / {number2}? ")) 
     
     while answer != number1 / number2:
        print("wrong!")
        wrong+=1
     else:
        print(f"Correct. The correct answer is {number1 / number2}.")
        right+=1
     again = input(f"Do you want to try another division problem? (yes/no/restart). YOU GOT {right} correct and {wrong} wrong ")
     if again.lower() == "yes":
        continue
     elif again.lower() == "no":
        print(f"Thanks for playing! YOU GOT {right} correct and {wrong} wrong")
        exit()
     elif again.lower() == "restart":
        break  
    

def multiplication():
    global right,wrong
    while True:
     number1 = random.randint(1, 10)
     number2 = random.randint(1, 10)
     answer = int(input(f"What is {number1} * {number2}? ")) 
     
     while answer != number1 * number2:
        print("wrong")
        wrong+=1
     
     print(f"correct The correct answer is {number1 * number2}.")
     right+=1
     
     again = input(f"Do you want to try another multiplication problem? (yes/no/restart). YOU GOT {right} correct and {wrong} wrong ")
     
     
     if again.lower() == "yes":
         continue
     elif again.lower() == "no":
        print(f"Thanks for playing! YOU GOT {right} correct and {wrong} wrong")
        exit()
     elif again.lower() == "restart":
        break
     
def game():
  while True:
   welcome=input("Welcome at gujjars flashcards what game would you like to play today?")
  
   if welcome.lower()=="addition":
     print("great choice")
     addition()
   elif welcome.lower()=="substraction":
     print("great choice")
     substraction()
   elif welcome.lower()=="multiplication":
      print("great choice")
      multiplication()
   elif welcome.lower()=="division":
     print("great choice")
     division()
   else:
     print("damn u missd it ")
     input("hit again")
game()  





