def guess_game():
 print("Welcome to number guessing game!")
 print("Instructions:")
 print("1.I will think of a number")
 print("2.You have to guess the number i am thinking")
 print("3.enter the number to guess")
 print("4.You can guess the number by reading the hints given")
 print("**Note: For your 1st attempt you will not have hint")
 
 a=str(input("Enter your name:"))
 n=int(input("Enter any number to start the game :"))
 x=(n*7+13)%101
 attempts=0

 while True:
   guess=int(input("Enter a number bettween 0 and 100:"))
   if guess<0 or guess>100:
     print("Ohh no! please enter only 0 to 100.")
     continue
   attempts+=1
   if x%2==0:
     print("Hint: The number is EVEN")
   else:
     print("Hint: The number is ODD")

   if guess<x:
     print("That guess was tiny! Go Higher!")
   elif guess>x:
     print("That guess went to space! Lower it.")
   else:
     print("Boom! You nailed it!",a)
     print("You got the correct answer!")
     print("Number of Attempts:",attempts)
     print("Number was:",x)
     break
guess_game()