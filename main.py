#smark-access-system
import sys

a="smart access system"
a=a.title().center(70)
print(a)

blocked_users=["saba", "aaryan" , "kainat"]
name=input("Enter your name :")
name=name.strip().title()
is_blocked=name.lower() in blocked_users
if is_blocked:
   print("you are permanently blocked from the access!",name )
   sys.exit()
     
else:
    print("welcome!", name)


age=int(input("Enter your age :"))
print(age)
is_adult=age >= 18
print ("Adult status" ,is_adult)


while True:
 info=input("Do you have any access card? (yes/no) :")
 info=info.strip().lower() 

 if info == "yes" or info== "no":
      break
 else:
      
  print("Invalid response. Please enter 'yes' or 'no'")
   
has_card=info == "yes"
print("card status" , has_card)
pin="12345"
correct_pin=False


for i in range(3):
 e_pin=input("Please enter pin :")
 e_pin=e_pin.strip().lower()
 correct_pin=e_pin ==pin
 print("Pin verification :",correct_pin)
 if correct_pin:
     break
 else:
    print("incorrect pin* please try again!")

    remaining=2-i
    if remaining ==2:
       print("2 attempts left!")
    elif remaining ==1:
       print("1 attempt left!")
    else:
     print("too many unsuccessful attempts. Account blocked!")
     sys.exit()

access_granted= is_adult and has_card and correct_pin and not is_blocked
print("Access granted", access_granted)
if access_granted:
    print("welcome! Access Granted.")
else:
    print("Sorry! Access Denied.")

