import xlwt
import xlrd
"""
@author: Phumelela Mdluli
@description: a simple file to refine excel data. It is advisable that you open up your file and review its contents before you run it through this script.
"""
def excelrefine():
  global fileName, excelBook, excelSheet, excelSheetInformation

  intro = introduction() # This section introduces the program.
  if (1 != intro):
    print "Error: failed to startup."
    return 0

  book = fileread() # This function reads from the excel file. It is faster to read the document once and access the information from memory.
  if (1 != book):
    print "Error: failed to read file."
    return 0

  print "\nSpreadsheet file read. Finding a spreadsheet to read."
  sheet = sheetread() # Given any document, we first have to know which sheet to read from.
  if (1 != sheet):
    print "Error: failed to read sheet(s)."
    return 0

  print "\nSheet read. Processing spreadsheet data."
  excelSheetInformation = {'rowRange':excelSheet.nrows,'colRange':excelSheet.ncols,'count':0,'headingsFound':False,'cellContent':[],'output':""}
  data = sheetdata() # NB: count is the row # of the row with the column headings.
  if (1 != data):
    print "Error: failed to read data."
    return 0
  

  exit(1)
  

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
  end = False
  global excelBook, fileName
  while end == False:
    directory = raw_input("Please enter the complete file directory? ")
    # Windows preset; directory = "c:\python26\\"  
    fileName0 = raw_input("Please enter the name of the spreadsheet file that you would like to read from: ")
    # Test file for production; fileName0 = "student information"    
    directoryo = directory+fileName0
    
    try:
      fileName = directory+".xlsx"     #to handle office 2007 (ext: .xlsx)
      excelBook = xlrd.open_workbook(fileName, "rb")
      end = True
    except:
       try:
         fileName = directory + ".xls" #to handle office 2003 or earlier (ext: .xls)
         excelBook = xlrd.open_workbook(fileName, "rb")
         end = True
       except:
         print "Could not find the requested file. Would you like to try again?"
         response = raw_input("(Y/n)")
         if (response == "Y" or response == "y"): 
           end = False
         else:
           end = True
           return 0

  return 1


def sheetread():
  # ---- Reads the excel book to expose sheets ----
  global excelSheet, excelBook, fileName
  sheetFound = False
  while (sheetFound == False):     
    print "----------------------------------"
    print "(1)  Show sheet name(s). "
    print "(2)  Select sheet: "
    response = raw_input("----------------------------------\n")
    response = int(response)

    if (response == 1):
      print "----------------------------------"
      print "Sheets found in ",fileName, "\n"
      count = 1
      for sheet_name in excelBook.sheet_names():
        print "(",count,")",sheet_name
        count += 1
      print "----------------------------------"
      sheetFound = False
    elif (response == 2):
      sheetRef = raw_input("Enter the sheet by name or numeric-index: ")
      if (sheetRef.isdigit()):
        sheetRef = int(sheetRef)
        sheetRef -= 1
        excelSheet = excelBook.sheet_by_index(sheetRef)
        sheetFound = True
      elif (sheetRef.isalpha()):
        excelSheet = excelBook.sheet_by_name(sheetRef)
        sheetFound = True
      else:
        print "----------------------------------"
        print "Input not recognize, please try again. "
        sheetFound = False        
    else:
      sheetFound = True
      return 0

  return 1


def sheetdata():
  global excelSheet, excelSheetInformation

  row = excelSheetInformation['rowRange']
  col = excelSheetInformation['colRange']
  count = excelSheetInformation['count'] 
  headings = excelSheetInformation['headingsFound']
  cellContent = excelSheetInformation['cellContent']
  output = excelSheetInformation['output']
  

  # *** What I need this program to do... ***
  # i got raw excel data, i need this to format it enmas... similar to what a web form would do      
  # read the headings and determine the data type of the cell
  # apply that to each column!!!
  # determine if a column should be all caps, all lowercase, or first letter caps
  # 
  # 
  #Identify the row with the table headings
  print "Which row contains the column headings? "  
  while ( headings == False and count < row ):
    print "----------------------------------------------------------------------------------------------"
    cellContent = excelSheet.row_values(count,start_colx=0, end_colx=col)
    for x in range (en(cellContent)):        
      cellContent[x] = str(cellContent[x])
      if (cellContent[x] == " "):
        output += "   "
      else:
        output += cellContent[x]
        output += str("  |  ")   
        
    print "Headings: ", output
    print "----------------------------------------------------------------------------------------------"    
    response = raw_input("Enter (c) if these are the correct headings. Otherwise, enter (n) to inspect the next rows... " )
    if ( response == "n"):
      headingsFound = False
      count += 1
    else:
      if (response == "c"):
        headingsFound = True
      else:
        print "Unrecognized input"
        headingsFound = False
  
  excelSheetInformation['rowRange'] = row
  excelSheetInformation['colRange'] = col
  excelSheetInformation['count'] = count
  excelSheetInformation['headingsFound'] = headings
  excelSheetInformation['cellContent'] = cellContent
  excelSheetInformation['output'] = output
  return 1


excelrefine()
# -------------------------------------------------------------------------->>
"""    
  #Next we want to enter the column headings to filter
  
  #print Current

  #Now that we have the excel document that we need. We must ask for the student names from the user.
  numStudents = raw_input("How many students do you need information for? ")
  numStudents = int(numStudents)

  #Next we must create an array in which to store the student names.
  #Then prompt the user for the student id because it is impossible to make a mistake with this piece of information.
  counter = 0
  names = []
  IDs = [] 
  print "\nPlease append the student information first."
  print "--------------------------------------------"
  while counter != numStudents:
      print "\nPlease enter the student id number of student ", counter+1,": "
      #Counter is useful for the user to make sure they are not inputing the wrong information at any given time.
      studentID = raw_input()
      studentName = raw_input("Please enter the student's first name: ")
      #Store information
      names.append(studentName)
      IDs.append(studentID)
      
      counter +=1
  
  #Next we have to prompt the user for the information which they to filter from the old excel sheet.
"""

# -----Reserve-Code--------------------------------------------------------->>
"""
  --Module code-----
  xlrd.open_workbook        Returns a workbook to edit.

  --Workbook code---
  book.nsheets              Returns the number of sheets in a workbook.
  book.sheet_names()        Returns the names of the sheets in the workbook.
  book.sheet_by_index(0)    Returns a sheet onject.


  --Sheet code-----
  sheet.name                          Returns the name of the sheet.
  sheet.nrows                         Returns the number of rows.
  sheet.ncols                         Returns the number of columns.
  sheet.cell(row_index, col_index)    Returns the cell object referenced.

  --Cell code------
  cell.value                          Returns the contents of the referenced cell. 
  cell.colname(col_index)
"""
