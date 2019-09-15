#! /usr/bin/env python
import os
import xlwt
import xlrd

def editSheet(mySheet):
	print """\nWhat edits would you like to implement?
	
	1) Convert cell text to Uppercase
	2) Convert cell text to Lowercase
	3) Convert first letter of first word to Uppercase

	"""
	editOption = raw_input(">>")

	print  """\nWhich column would you like to apply this to?"""
	
	if (editOption==1):
		
	elif (editOption)==2:
	elif (editOption==3):

def printFromSheet(mySheet, _ALL, HeadingsRowNum):
	# get sheet variables
	rowRange = mySheet.nrows-1
	colRange = mySheet.ncols
	count = HeadingsRowNum+1
	terminate=False	

	if (_ALL):
		print "--------------------------------------"

	while (terminate==False and count<=rowRange):
		# PRINT BY ROW
		if (_ALL==False):
			print "--------------------------------------"
			cellContent = mySheet.row_values(count,start_colx=0, end_colx=colRange)
			output = ""
			for x in range (len(cellContent)):
				cellContent[x] = str(cellContent[x])
				if (cellContent[x] == " "):
					output += "  "
				else:
					output += cellContent[x]
					output += str(" | ")
		
			print "Row ",count+1,": ", output
			print "--------------------------------------"
			response = raw_input("Enter (n) to inspect the next rows, or enter (c) to cancel row inspection... ")
			if (response.lower()=="n"):
				terminate=False
				count+=1
			else:
				if (response.lower()=="c"):
					terminate=True
				else:
					print "Unrecognized input"
					terminate=True
					continue
		# PRINT ALL
		else:
			terminate=False	
			cellContent = mySheet.row_values(count,start_colx=0, end_colx=colRange)
			output = ""
			for x in range (len(cellContent)):
				cellContent[x] = str(cellContent[x])
				if (cellContent[x] == " "):
					output += "  "
				else:
					output += cellContent[x]
					output += str(" | ")
			print output
			print count, rowRange
			count+=1

def excelRefine():
	introduction = "Excel Data Filter 1.0.0 (c) May 2013\n"
	introduction = introduction+"--------------------------------------\n"
	introduction = introduction+""
	introduction = introduction+"Authors: Henrish Maluleka\n"
	introduction = introduction+"         Phumelela Mdluli\n" 

	print introduction
	
	end = False
	while end==False:
		directory = os.getcwd()
		print "The current working directory is: "+directory
		response = raw_input("Would you like to change it? Y/N  ")
		if (response.lower()=="y"):
			directory = raw_input("Enter the directory path for your file: ")	
			os.chdir(directory)

		fileName = raw_input("Please enter the file name (do not include the extension): ")

		try:
			fileNameX = directory+"/"+fileName+".xlsx" #to handle Office 2007 (ext: .xlsx)
			end = True		
		except:
			print "File not in xlsx format."
			end = False

		try:
			fileNameX = directory+"/"+fileName+".xls" #to handle Office 2003 or earlier (ext: .xls)
			end = True
		except:
			print "File not in xls format.\nFile could not be found. Please check the file and try again."
			end = False
	
	excelBook = xlrd.open_workbook(fileNameX, "rb")
	#Given any document, we first have to know which sheet to read from.
	print "\nFile read. Select the next option: "

	sheetFound = False
	while (sheetFound == False):
		print "--------------------------------------"
		print "(1) Show sheet names. "
		print "(2) Enter sheet name. "
		response = raw_input("--------------------------------------\n")
		response = int(response)

		if (response==1):
			print "--------------------------------------"
			print "Sheets found in ",fileName,"\n"
			count = 0
			for sheet_name in excelBook.sheet_names():
				count+=1
				print "(",count,")",sheet_name

			print "--------------------------------------"
			sheetIndex = raw_input("Which sheet would you like to access: ")
			sheetIndex = int(sheetIndex)
			sheetIndex -= 1

			try:
				sheet = excelBook.sheet_by_index(sheetIndex)
				sheetFound = True
			except:
				print "Error: Unrecognized value or index out of bounds."
				sheetFound = False
				continue
		else:
			if (response==2):
				print "--------------------------------------"
				sheetName = raw_input("Sheet Name: ")
				try:
					sheet = excelBook.sheet_by_name(sheetName)
					sheetFound = True
				except:
					print "Error: Invalid name. Please check that the sheet is spelled correctly, or that it exists and try again."
					sheetFound = False
					continue
			else:
				print "--------------------------------------"
				print "Input not recognized, please try again. "
				sheetFound = False
				continue
	# ========================================================

	# Identify the column headings
	rowRange = sheet.nrows
	colRange = sheet.ncols
	count = 0
	headingsFound = False
	print "\n\n... Checking rows for column headings...  "
	while (headingsFound==False and count<rowRange):
		print "--------------------------------------"
		cellContent = sheet.row_values(count,start_colx=0, end_colx=colRange)
		output = ""
		for x in range (len(cellContent)):
			cellContent[x] = str(cellContent[x])
			if (cellContent[x] == " "):
				output += "  "
			else:
				output += cellContent[x]
				output += str(" | ")
		
		print "Headings: ", output
		print "--------------------------------------"
		response = raw_input("Enter (c) if these are the correct headings. Otherwise, enter (n) to inspect the next rows... ")
		if (response.lower()=="n"):
			headingsFound=False
			count+=1
		else:
			if (response.lower()=="c"):
				print "\nHeadings found on row number ",count+1
				headingsFound=True
			else:
				print "Unrecognized input"
				headingsFound = False
				continue
	#
	processing=True
	while (processing):
		print "How would you like to proceed?\n(1) Print entire sheet\n(2) Print row by row\n(3) Edit the current sheet\n(4) End Program"
		response = raw_input(">> ")
		if (response=="1"):
			print "Heading: ",output # consider variable scope here!
			printFromSheet(sheet,True,count)
		elif (response=="2"):
			print "Heading: ",output # consider variable scope here!
			printFromSheet(sheet,False,count)
		elif (response=="3"):
			editSheet(sheet)
		elif (response=="4"):	
			print "User terminated program."
			processing=False
		else:
			print "Error. Unrecognized input. Terminating program."
			processing=False


excelRefine()