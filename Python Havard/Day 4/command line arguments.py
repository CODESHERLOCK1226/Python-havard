#At the location 0 of the list sys.argv[] the name of the program is stored. And at 1 the input. We can also print the full name if we just print "Aniket Samanta"
#Python will just read it as whole name and will print it fully.
'''import sys
print("hello, my name is ",sys.argv[2])'''
#Handling indexing error with exceptions
'''import sys
try:
    print("hello, my name is ",sys.argv[1])
except IndexError:
    print("Too less arguments")'''
#Handling indexing error with if else
'''import sys
if len(sys.argv) <2:
    print("Too less arguments")
elif len(sys.argv) >2:
    print("Too many arguments")
else:
    print("Hi my name is ",sys.argv[1])'''
# sys.exit
import sys
if len(sys.argv) <2:
    sys.exit("Too less arguments")
elif len(sys.argv) >2:
    sys.exit("Too many arguments")

print("Hi my name is ",sys.argv[1])
