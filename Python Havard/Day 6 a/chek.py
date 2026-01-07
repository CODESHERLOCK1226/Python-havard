from Calculator import square
def main():
    check()

def check():
    try:
        assert square(3)==9
    except AssertionError:
        print("expected 9")
    try:
        assert square(-3)==9
    except AssertionError:
        print("expected 9")
    try:
        assert square(-2)==4
    except AssertionError:
        print("expected 4")
if __name__=="__main__":
    main()