import xlwt
import xlrd

def excelRefine():
    #This section introduces the program.
    #-----------------------------------------------------------------------------------------------------------------------
    introduction =              "Excel Data Filter 1.0.0 (c) May 2013\n"
    introduction = introduction+"------------------------------------\n"
    introduction = introduction+""
    introduction = introduction+"Authors: Henrish Maluleka\n"
    introduction = introduction+"         Phumelela Mdluli\n"
    print introduction

    #This section reads from the excel file. It is faster to read the document once and access the information from memory.
    #----------------------------------------------------------------------------------------------------------------------
    #First we have to read the file from source, and store everything to memory for faster access.
    end = False
    while end == False:
        #directory = raw_input("Please enter the file directory (e.g. C:\directory\): ")
        directory = "c:\python26\\"  
        #fileName0 = raw_input("Please enter the name of the excel Spreadsheet you would like to read from: ")
        fileName0 = "student information"
    
        directory = directory+fileName0
    
        try:
            fileName1 = directory + ".xlsx"     #to handle office 2007 (ext: .xlsx)
            excelBook = xlrd.open_workbook(fileName1, "rb")
            end = True
        except:
            try:
                fileName2 = directory + ".xls" #to handle office 2003 or earlier (ext: .xls)
                excelBook = xlrd.open_workbook(fileName2, "rb")
                end = True
            except:
                print "Could not find the requested file, please try again. "
                end = False

    #Given any document, we first have to know which sheet to read from.
    print "\nFile Read. Select the next option: "
    sheetFound = False
    while (sheetFound == False):
        
        print "----------------------------------"
        print "(1)  Show sheet names. "
        print "(2)  Enter sheet name: "
        response = raw_input("----------------------------------\n")
        response = int(response)

        if (response == 1):
            print "----------------------------------"
            print "Sheets found in ",fileName0, "\n"
            count = 1
            for sheet_name in excelBook.sheet_names():
                print "(",count,")",sheet_name
                count += 1

            print "----------------------------------"
            sheetIndex = raw_input("Which sheet would you like to access: ")
            sheetIndex = int(sheetIndex)
            sheetIndex -= 1
            sheet = excelBook.sheet_by_index(sheetIndex)
            sheetFound = True
        else:
            if (response == 2):
                print "----------------------------------"
                sheetName = raw_input("Sheet Name: ")
                sheet = excelBook.sheet_by_name(sheetName)
                sheetFound = True
            else:
                print "----------------------------------"
                print "Input not recognize, please try again. "
                sheetFound = False
            
    
    #This sections prompts the user for information to extract from the excel file.
    #-----------------------------------------------------------------------------------------------------------------
    #First we have to identify the row with the column headings.
    rowRange = sheet.nrows
    colRange = sheet.ncols
    count = 0
    headingsFound = False
    print "Which row contains the column headings? "
    
    while (headingsFound == False & count <= rowRange):
        
        print "----------------------------------------------------------------------------------------------"
        cellContent = sheet.row_values(count,start_colx=0, end_colx=colRange)
        output = ""
        for x in range (len(cellContent)):
            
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
    #NB: count is the row # of the row with the column headings.
                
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

#-----Reserve-Code--------------------------------------------------------->>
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
