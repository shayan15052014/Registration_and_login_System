
#---------------------------------------Creating account in super anime--------------------------------------

print("  ---------------------------------Welcome to super anime------------------------------------")
print("please enter some information to create an account")
FN = input("enter your firstname: ")
LN = input("enter your lastname: ")
print ("username is",FN + LN)
email_adres = input("enter your email adres: ")

if "@" and "." in email_adres:
    print("your email format is correct")
        
    pasword = input("enter your pasword: ")
    confirm_pasword = input("enter your pasword again to just confirm your pasword: ")

    if pasword == confirm_pasword:
        print("your pasword is correct")
        print("congratulation, you have created your account on super anime. Now you can enjoy your favorite anime!")
    else:
        print("your pasword is wrong")
        exit()

    
else:
    print("your email format is wrong")
    exit()



#-------------------------------------fill in the login form-------------------------------------------------


print("Now, after successfully creating an account in super anime, please fill this login form to login in super anime.")

username = input("enter your username: ")

if username == FN + LN:
    print("correct username")
else:
    print("wrong username")


pasword = input("enter your pasword: ")

if pasword == pasword and confirm_pasword:
    print("correct pasword")
else:
    print("wrong pasword")


if username == FN + LN and pasword == pasword and confirm_pasword:
    print("Congratulation, you have been logged in.")
else:
    print("wrong information! Please try again")


#===========================================================================================================
#===========================================================================================================
