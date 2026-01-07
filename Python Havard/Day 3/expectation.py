#value error
'''try:
    x=int(input("What's the value of x?"))
    print(f"The value of x is{x}") 
except ValueError:
    print("You haven't entered an integer! Please enter a valid number.")'''

#Handling a NameError
'''try:
    x=int(input("What's the value of x?"))
except ValueError:
    print("You haven't entered an integer! Please enter a valid number.")
except:
    print(f"The value of x is{x}") '''
#Now I'm insisting the user to enter a valid input atleast once, otherwise we are keeping the user in a continuous loop
'''while True:
    try:
        x=int(input("What's the value of x? "))
    except ValueError:
        print("You haven't entered an integer! Please enter a valid number.")
    else:
        print(f"The value of the number is{x}")
        break'''
#using get_int
'''def main():
    x=get_int()
    print(f'The value of x I {x}')
def get_int():
    while True:
        try:
            x=int(input("What's the value of x? "))
        except ValueError:
            print("You haven't entered an integer! Please enter a valid number.")
        else:
            return x # Here is kind of stronger than break as it break out of the loop as weel as return the value of X.
main()'''
# Another refinement
'''def main():
    x=get_int()
    print(f'The value of x is {x}')
def get_int():
    while True:
        try:
            return int(input("What's the value of x? "))
        except ValueError:
            print("You haven't entered an integer! Please enter a valid number.")
main()'''
# Pass Keyword just pass the wrong input and instead run the program without showing uncessary prompts
'''def main():
    x=get_int()
    print(f'The value of x is {x}')
def get_int():
    while True:
        try:
            return int(input("What's the value of x? "))
        except ValueError:
            pass
main()'''
# Using function argument "prompt keyword"
def main():
    x=get_int("What's x? ")
    print(f'The value of x is {x}')
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass
main()
       
