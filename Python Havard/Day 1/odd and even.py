'''def even(num):
    if is_even(num):
        print("Even")
    else:
        print("Odd")
def is_even(y):
    return y%2==0
x=int(input("Give a number"))
even(x)'''
# Match and case
def house(name):
    match name:
        case "Harry" | "Hermoine" | "Ron":
            print("Gryffindor")
        case "Ron":
            print("Slytherin")
        case _:
            print("WHO??")
name=input("Enter a name: ")
house(name)