#! /usr/bin/env python
import xlrd
import os
#import xlwt

"""
@author: Phumelela Mdluli
@description: a simple file to refine excel data. It is advisable that you open up your file and review its contents before you run it through this script.
@version: 1.2
@license: GPL v2.0
"""
global fileName, excelBook, excelSheet, excelSheetInformation
def excelRefine():
  global fileName, excelBook, excelSheet, excelSheetInformation
  intro = introduction() # This section introduces the program.
  if (1 != intro):
    print "Error: failed to startup. Terminating the script."
    return 0

  book = fileread() # This function reads from the excel file. It is faster to read the document once and access the information from memory.
  if (1 != book):
    print "Error: failed to read file. Terminating the script."
    return 0

  """	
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
  """
# ============================================================================================>>>

def introduction():
  # ---- Introduces the program ----
  introduction = "Excel Data Filter 1.0.1 (c) May 2013\n"
  introduction = introduction+"------------------------------------\n"
  introduction = introduction+""
  introduction = introduction+"Authors: Phumelela Mdluli"
  print introduction
  return 1

def fileread():
  # ---- Reads an excel file ----
  global excelBook, fileName
  end = False
  while end == False:
    directory = os.getcwd()
    print "The current working directory is: "+directory+". Would you like to change it?"
    response = raw_input("Y/N ")
    response = response.strip()
    if (response == "Y" or response == "y"):
      directory = raw_input("Enter the complete directory path for your file: ")	
      os.chdir(directory)
    else:
      # keep default directory
      pass
    fileName = raw_input("Please enter the file name (do not include the extension): ")
    directory = directory+fileName
    end = True
    try:
      excelBook = xlrd.open_workbook(directory+".xlsx", "rb") #to handle office 2007 (ext: .xlsx)
    except:
      print "File not in xlsx format."
      try:
        excelBook = xlrd.open_workbook(directory + ".xls", "rb") #to handle office 2003 or earlier (ext: .xls)
      except:
        print "File not in xls format.\nFile could not be found.\nPlease check the file name.\nWould you like to try again?"
        response = raw_input("(Y/n)")
        response = response.strip()
        if (response == "Y" or response == "y"): 
          end = False
        else:
          pass
      finally:
        pass
    finally:
      pass

  return 1

excelRefine()