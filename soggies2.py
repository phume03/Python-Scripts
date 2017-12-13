import random

def soggies2():                     #My objective is to "COLLECT THEM ALL"
    collection = []
    trial = 1
    for x in range(11):           
        collection.append(0)     #Setting the list to all zeros
        
    card = random.randrange(11)   #Generating a random card. 
    boxes=0                         #Starting count for the number of cereal boxes.
    zeroBoxes=0
    for i in range(11):
        
        while collection[i]==0:
            card = int(card)
            collection[card] += 1        
                          
            boxes += 1
            zeroBoxes = collection[0]+1
            zero = zeroBoxes-1
            card = random.randrange(11) #Generating the next random card
    finalBoxes = boxes - zero
    print "On trial" ,trial,",the number of boxes required to complete the collection is" ,finalBoxes, "."
        

