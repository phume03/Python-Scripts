import random

def dice():
    freq = []

    for i in range(0,7):
        freq.append(0)

    for roll in range(601):
        result = random.randrange(0,7)

        freq[result]=freq[result]+1
    
    for i in range(1,7):
        print "The number of" ,i,"'s is " ,freq[i],"."
        count = count+freq[i]

