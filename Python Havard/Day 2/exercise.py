def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not (2 <= len(s) <= 6):
        return False
    if not (s[0].isalpha() and s[1].isalpha()):
        return False
    if not s.isalnum():
        return False
    found_digit = False
    for char in s:
        if char.isdigit():
                if found_digit==False:
                    if char == '0':
                        return False
                found_digit=True
        elif found_digit==True:
            return False  
    return True
main()
