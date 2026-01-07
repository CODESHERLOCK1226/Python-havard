def main():
    x= get_int("what's x?")
    print(f"the value of x is {x}")
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass
main()