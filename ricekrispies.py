''' Simulation of searching for a secret prize in a box of Rice Krispies. How many randomly chosen boxes until I complete my collection?
 My objective is to COLLECT ALL THE CARDS'''

import random
def ricekrispies():
    collection = []

    # repeat for experimental accuracy or to check the consistency of the algorithm
    for trial in range(0,26):

        # Collecting 11 Cards, numbered 1 to 10
        for x in range(11):           
            collection.append(0)
            
        card = random.randrange(11)
        boxes=0
        zeroBoxes=0
        for i in range(11):
            while collection[i]==0:
                card = int(card)
                collection[card] += 1        
                              
                boxes += 1
                zeroBoxes = collection[0]+1 # collection[0] is always 1
                zero = zeroBoxes-1 # should always be 1
                card = random.randrange(11)

        finalBoxes = boxes - zero # not including the one box which gave us card 0
        print "On trial" ,trial,",the number of boxes required to complete the collection is" ,finalBoxes, "."
 
ricekrispies()
