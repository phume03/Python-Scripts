#! /usr/bin/env python
# @author: Phumelela Mdluli
# @description: Sorting algorithms written in python. Default array size is 10, and the minimum array value is 0 while the maximum is 100.
import random as rand
import array as arr
Array_Size = 10
Unsorted_Array = arr.array('i',())

for index in range(0,Array_Size):
  Unsorted_Array.append(rand.randint(0,100))


def bubblesort(Array1):
  print "Unsorted Array: ",Array1.tolist()
  for i in range(0,len(Array1)-1):
    for j in range(i+1,len(Array1)):
      if (Array1[i]>Array1[j]):
        temp=Array1[i]
        Array1[i]=Array1[j]
        Array1[j]=temp
  
  print "Sorted Array (Bubble Sort): ",Array1.tolist(),"\n"

def main():
  print "\nPython 2 Sorting Algorithms"
  print "Given the following array, how would you like to sort the given numbers (N)?"
  global Unsorted_Array
  Array_toSort=arr.array('i',Unsorted_Array.tolist())
  print "Unsorted Array: ",Unsorted_Array.tolist()
  sort_array=True
  while (sort_array!=False):
    print "These are the basic sorting algorithms\n1) Bubble Sort\n2) \n3) Exit"
    response=raw_input("Enter your choice:")
    response=int(response)
    if (response==1):
      bubblesort(Array_toSort)

    elif (response==2):
      print ""

    elif (response==3):
      print "Exiting!"
      sort_array=False

    else:
      print "Error: Unrecognized input, exiting!"
      sort_array=False

main()
