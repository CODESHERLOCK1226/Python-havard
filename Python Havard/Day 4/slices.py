'''import sys
if len(sys.argv)<2:
    sys.exit("Too few arguments")
    #[1:] slice the list
for name in sys.argv[1:]:
    print("Hi my name is ",name)'''

#cowsay have functions like trex and cow

import cowsay
import sys
if len(sys.argv)==2:
    cowsay.trex("Hi"+sys.argv[1])