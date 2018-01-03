#! /usr/bin/env python
# @author: Phumelela Mdluli
# @name: Python Tutorial
# @description: these were meant to be my personal notes from taking a python tutorial, however in an effort to participate in the developer community a tutorial was born.
# @improvements: introduce a GUI to make it easier for absolute beginners.
# @license:


def quitFunc():
	print "Done"
	spaceFunc()


def basicsFunc():
	print "***Basics***"
	print ""
	x=3
	f=3.141529
	name="Python"
	big=358315791L
	z=complex(2,3)
	print "The python programming language makes use of variables. A variable is specially assigned, temporary storage space in random access memory. Variables are used to store data while a program executes. Variables can store;\nintegers e.g. x= integer\nSo, x=",x,",\nfloating points e.g. f=float\nSo,f=",f,",\nstrings e.g. name='string'\nSo, name=",name,",\nlong integers e.g. big=000L\nSo,big=",big,",\ncomplex numbers e.g. z=complex(2,3)\nSo, z=",z,"."
	print ""
	print "We can perform operations (arithmetic, string manipulation, or general data manipulation) using the stored data. For example;"
	x=3
	y=8
	print "x=",x
	print "y=",y
	print "sum = x+y"
	sum=x+y
	print "So, sum=",sum
	spaceFunc()


def ctrlFlow():
	print "***Control Flow***"
	print "This is an exercise in simple flow logic. We can make the program decide which code fragment to execute at any one given moment during execution. Consider the following pseudo code;"
	print "if x is comparable to (some-value)\n\texecute this code\nelse\n\texecute this code"
	print ""
	print "In python syntax, this reads;"
	print "if x < y:\n\tprint x is less than y\nelse:\n\tprint x is greater than or equal to y"
	print ""
	print "Note two things, mathematics rules of inclusivity and exclusivity, and the comparison in the \'else\' statement is implied. Let us see our code in action:"
	print ""
	print "Let y be 10;"
	x=3
	print "x = ",x
	if x<10:
		print "x is smaller than 10"
	else:
		print "x is bigger than 10 or equal"
	print ""
	age=30
	print "More applications.\nage = ",age
	print "- Guess my age, you have 1 chance!"
	guess = int(raw_input("Your Guess: "))
	if guess!=age:
		print "Wrong!"
	else:
		print "Correct"

	print "We can nest conditional statements forming more complicated logic statements."
	a=12
	b=33
	print "a = ",a
	print "b = ",b
	if a>10:
		if b>20:
			print "Good"
	print "The previous conditions, test if a is greater than 10, and then, if b is greater than 20. What happens if anyone is false? What if a is greater than 10 but b is less than 20? What if b is greater than 20 and a is less than 10?"
	print "Let us play the guessing game again."
	print "- Guess my age!"
	guess = int(raw_input("Your Guess: "))
	if guess>10 and guess<20:
		print "In range"
	else:
		print "Out of range"
	print "According to the output, we have both an upper-bound and a lower bound on our test. What are the bounds, are you certain of them? How did the programmer manage this?"
	print "Finally, note that our guessing games only run once. What if I want to give the user more than one guess? What if the user would like to play multiple times without restarting the whole application?\nFor this we would use \'LOOPS\'. There are different kinds of loops, and each one applies in very specific situations."
	spaceFunc()


def userInput():
	print "***User Input***"
	print ""
	print "The python programming language recognizes user input from the keyboard. Recognition of keystrokes allows the programmer to create interactive programs. They are called interactive because the user input interupts the flow of the code. Consider programs such as the games on your mobile telephone device (cellphone). These games are typically designed to accept information from the cellphone user, e.g. a name for the user with the highest score."
	print ""
	print "Try it yourself..."
	x=int(raw_input("Enter an integer value for x: "))
	y=int(raw_input("Enter an integer value for y: "))
	sum=x+y
	print "Remember sum=x+y,"
	print "So, sum=",sum
	print ""
	print "The function to use is raw_input() e.g. raw_input('message to user'). We can store the entered result into a variable for later use i.e. name=raw_input('enter your name'). The python programming language always accepts user data as a string. Before we can perform arithmetic operations, we need to tell python to convert the data into an integer. To do this, we use the int() function. This function accpets a string as a parameter, and outputs an integer. "
	spaceFunc()


def stringsFunc():
	print "***Common String Operations***"
	print ""
	print "If you started with the basics, you may have learned that python can store string data to memory (variables). This is a lesson in string basics."
	s="Hello Python"
	print "s: ",s
	print "s[0]: ",s[0]
	print "s[0:2]: ",s[0:2]
	print "s[3:5]: ",s[3:5]
	print "s[6:]: ",s[6:]
	print "s+' '+s: ",s+' '+s
	print "We can edit a string using the replace function. It will change all occurrences of a particular word with another. So, s.replace('Hello','Thanks'): ",s.replace('Hello','Thanks')
	print ""
	print "Python allows you to perform comparisons between two string variables."
	sentence1="The cat is blue"
	sentence2="cat"
	print "sentence 1: ",sentence1
	print "sentence 2: ",sentence2
	print "if sentence 1 equals sentence 2\n\tprint equal\nelse if sentence 1 is not equal to sentence 2\n\tprint not equal"
	print ""
	if sentence1==sentence2:
		print 'equal'
	else:
		print 'not equal'
	print ""

	print "We may also use the \"in\" keyword to check if one string contains another."
	print "if sentence 2 is in sentence 1\n\tprint sentence 2 was found in sentence 1\nelse if sentence 2 is not in sentence 1\n\tprint nothing"
	if sentence2 in sentence1:
		print sentence2+" was found in "+sentence1
	print ""
	s="Hello world"
	print "s: ",s
	print "length of s: ",len(s)
	s=s.upper()
	print "convert s to uppercase (s.upper()): ",s
	print "To convert s to lowercase, use s.lower()."
	str1="Python"
	str2=" is an okay beginner programming language."	
	print "String 1: ",str1
	print "String 2: ",str2
	print "String 1 + String 2: ",str1+str2	#print a concatenated string
	print "The python programming language uses the arithmetic plus (+) symbol to join or concatenate strings together."
	print ""
	print "In programming, a string of length 1 is normally referred to as a character. Computer languages were designed to represent most of the characters that we use in written languages. Some characters cannot be written directly into our code from the keyboard, as we program, because of the way a computer operates. For example, the space and tab characters. Thus, the programmer employs special symbolism to represent these characters in strings. \nFor example:\n- newline character (\\n), \n- tab character (\\t)"
	print ""
	print "Sometimes the programmer may wish to represent quoted (borrowed text) in a string. Quotation marks are coded as special characters (\\\"). \nThe word \"computer\" is in quotes.\n This convention prevails in most programming languages, as such this tutorial does not include an exhaustive list of the special characters."
	spaceFunc()


def listsFunc():
	print "***Lists***"
	print ""
	l=["Blue","Red","Yellow","Black"]
	print "list = ",l		#prints all elements in the list/array
	print "First list element (list[0]): ",l[0]	#prints the element at index 0
	print "Second list element (list[1]): ",l[1]	#prints the second elements in the list (index 1)
	l.append("Green")
	print "Add \"green\" to the list (list.append(green))."
	print "list = ",l
	print "Remove \"red\", and \"yellow\" from the list (list.remove(color))."
	l.remove("Red")
	l.remove("Yellow")
	print "list = ",l
	l.sort()
	print "Sort the list (list.sort())."
	print "list = ",l
	l.reverse()
	print "Reverse the list (list.reverse())."
	print "list= ",l
	print ""
	print "Python Tuples: a sequence of data elements separated by a comma e.g point = (m,n), point[0] = m, and point[1] = n."
	point=(3,4)
	point2=(2,6,12)
	print "(x,y) = ",point
	print "x = ",point[0]
	print "y = ",point[1]
	print "(a,b,c) = ",point2
	print "a = ",point2[0]
	print "b = ",point2[1]
	print ""
	print "Python Dictionaries: an unordered set of key, value pairs. A dictionary object is enclosed by a pair of curly braces. e.g. dict = {key 1: value 1, key 2: value 2}."
	words={}
	words["Hello"]="Bonjour"
	words["Yes"]="Oui"
	words["No"]="Non"
	words["Bye"]="Au Revoir"
	print "words = ",words
	print "words[\"Hello\"] = ",words["Hello"]
	print "words[\"No\"] = ",words["No"]
	print "Note that array, and tuple data is referenced using the data's place in the data-structure. On the other hand, dictionary data is referenced using the key."
	dictionary={}
	dictionary["Ford"]="Car"
	dictionary["Python"]="The Python Programming Language"
	dictionary[2]="This sentence is stored here."
	print "dictionary = ",dictionary
	print "dictionary[\'Ford\'] = ",dictionary['Ford']
	print "dictionary[\'Python\'] = ",dictionary['Python']
	print "dictionary[2] = ",dictionary[2]
	print "words = ",words
	del words["Yes"]
	print "To remove a word from the dictionary, use \"del words[key]\"."
	print "words = ",words
	print "We can reuse the old key, \"Yes\"."
	words["Yes"]="Oui!"
	print "words = ",words

	print "***DataType Casting***"
	x=3
	y=2.153153153153153153	
	print "If we assign two variables x and y integer values, we can change the data-type from integer to string using the str(integer) function. This is called type casting. Specifically, this is called explicit type casting. Some languages perform implicit type casting on compilation. \nGiven your understanding of string and integer operations, why do you think that this is a significant operation? \nHow can we reverse this operation?"
	print "x = ",x
	print "str(x) = \""+str(x)+"\""
	print "y = ",y
	print "str(y) = \""+str(y)+"\""
	print ""
	a="135.31421"
	b="133.1112223"
	print "a = \""+a+"\""
	print "b = \""+b+"\""
	c=float(a)+float(b)
	print "c = float(a)+float(b) = ",c
	spaceFunc()


def spaceFunc():
	print "\n--------------------------------------------\n"


def functions():
	print "***Functions***"
	print "A function is a group of code performing a particular operation. A function can have zero or more inputs, and zero or more outputs. By coding convention, it is prefered that a function have one output so that other programmers can trace what parts of the code the function affects. In some languages, a function may be referred to as a method among other names."
	print ""
	print "To declare a function in python, one must use the \'def\' keyword, followed by the function name. For example;\n\t\'def\' function_name(input 1, input 2, input x):\n\t\tinsert function code here\n\t\treturn output"
	print ""
	print "From the function, the returned output can be a variable, a print statement, or an indicator of function success or failure e.g. 0, 1, or -1. The output of the function can be used in another calculation, or stored in a variable if the function is called after a variable. If no return is declared, the function exits after execution." 
	spaceFunc()


def mainFunc():
	print "Hi there, this is a very basic python tutorial."
	exit=0
	while exit==0:
		response = raw_input("options:\n0) QUIT\n1) BASICS\n2) CONTROL FLOW\n3) USER INPUT\n4) STRINGS\n5) LISTS\n6) FUNCTIONS\n")

		response = int(response)
	
		#basics
		if response==1:
			spaceFunc()
			basicsFunc()
		
		#ctrl flow
		elif response==2:
			spaceFunc()
			ctrlFlow()

		elif response==3:
			spaceFunc()
			userInput()

		#strings
		elif response==4:
			spaceFunc()
			stringsFunc()

		#lists
		elif response==5:
			spaceFunc()
			listsFunc()

		elif response==6:
			spaceFunc()
			functions()
		else:
			spaceFunc()
			exit=1
			quitFunc()

mainFunc()
