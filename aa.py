# import random
# guess = int(input("Enter your guess: "))
#     if guess == random_number:
#         print("wow!! you won")

# while True:
#     guess = int(input("Enter your guess: "))
#     if guess == random_number:
#         print("wow!! you won")
#         break

#     elif guess > random_number:
#         print("Too high! Try again.")
#     elif guess < random_number:
#         print("Nooo Too low! try again")
#     else:
#         print("The number between 1 to 1000")
#     count+=1
#     print(f"total takes={count}")


# import random

# for n in range(1,6):       
#     random_choice=random.randint(1,3)

#     user=0
#     com=0

#     user_choice=int(input("Enter your choice:"))
#     print(f" Computer choice:{random_choice}")


#     if random_choice== user_choice:
#             print("Good Job!!😮‍💨 Draw")

#     elif random_choice==1 and user_choice==2:
#             print("User wins🎉💃!!")
#             user+=1

#     elif random_choice==1 and user_choice==3:
#             print("Computer Wins😅!!")
#             com+=1

#     elif random_choice==2 and user_choice==1:
#             print("Computer Wins😅!!")
#             com+=1 

#     elif random_choice==2 and user_choice==3:
#             print("User wins🎉💃!!")
#             user+=1

#     elif random_choice==3 and user_choice==1:
#             print("User wins🎉💃!!")
#             user+=1 

#     elif random_choice==3 and user_choice==2:
#             print("Computer Wins😅!!")
#             com+=1

#     else:
#             print("Invalid number")

    
            
#             if user>com:
#                 print(f"User won by {user} times")
#             else:
#                 print(f"Computer won by {com} takes")

# def add(a, b):
#     return a + b

# def subtract(a, b):
#     return a - b

# def multiply(a, b):
#     return a * b

# def divide(a, b):
#     if b == 0:
#         return "Cannot divide by zero"
#     return a / b

# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))

# print("1. Add")
# print("2. Subtract")
# print("3. Multiply")
# print("4. Divide")

# choice = input("Enter choice (1/2/3/4): ")

# if choice == "1":
#     print("Result:", add(num1, num2))
# elif choice == "2":
#     print("Result:", subtract(num1, num2))
# elif choice == "3":
#     print("Result:", multiply(num1, num2))
# elif choice == "4":
#     print("Result:", divide(num1, num2))
# else:
#     print("Invalid choice")

# class calculator:
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def add_num(self):
#         return self.a+self.b
#     def sub_num(self):
#         return self.a-self.b
#     def multiply_num(self):
#         return self.a*self.b


class Calculator:
    def __init__(self):
        self.a = int(input("Enter first number: "))
        self.b = int(input("Enter second number: "))

    def add_num(self):
        return self.a + self.b

    def sub_num(self):
        return self.a - self.b

    def multiply_num(self):
        return self.a * self.b

    def divide_num(self):
        if self.b != 0:
            return self.a / self.b
        

cal = Calculator()

print( cal.add_num())
print( cal.sub_num())
print( cal.multiply_num())
print( cal.divide_num())

