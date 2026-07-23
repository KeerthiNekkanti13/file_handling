"""Task 1 - r+ Mode 
Create a file named students.txt with a few student names. Open it using r+ mode, read the 
entire content, then move the cursor to the end and add one new student name without 
deleting existing data."""

with open('students.txt','w') as f:
    f.write('keerthi\n')
    f.write('sahithi\n')
    f.write('sathvik\n')
    f.write('Anisha\n')
    f.write('Minisha\n')
with open('students.txt','r+') as f:
    content=f.read()
    print(content)
    f.seek(0,2)
    f.write('Devansh\n')
with open('students.txt','r') as f:
    print(f.read())


"""Task 2 - r+ Mode 
Open marks.txt using r+ mode. Read the first line, then overwrite only the second line with 
updated marks. Display the final file content."""

with open('marks.txt','w') as f:
    f.write('keerthi-90\n')
    f.write('sahithi-85\n')
    f.write('sathvik-70\n')
with open('marks.txt','r+') as f:
    first_line=f.readline()
    print("First Line:",first_line)
    position=f.tell()
    f.seek(position)
    f.write('sahithi-95\n')
with open('marks.txt','r') as f:
    print("\nAfter Updating,Final Content:")
    print(f.read())


"""Task 3 - w+ Mode 
Open report.txt using w+ mode. Write five lines into the file, 
move the cursor back to the 
beginning using seek(0), and display all the contents. """

with open('report.txt','w+') as f:
    f.write('line1\n')
    f.write('line2\n')
    f.write('line3\n')
    f.write('line4\n')
    f.write('line5\n')
    f.seek(0)
    print(f.read())

"""Task 4 - a+ Mode 
Open log.txt using a+ mode. Append three new log messages. Then move the cursor to the 
beginning and print the complete file content. """

with open('log.txt','w') as f:
    f.write('welcome guys..!\n')

with open('log.txt','a+') as f:
    f.write('log opened\n')
    f.write('log on work\n')
    f.write('log closed\n')
    f.seek(0)
    print(f.read())


'''Task 5 - Mixed Challenge 
Create employee.txt. First use w+ mode to write employee details. Close the file. Reopen it 
in r+ mode to read all records and update one employee's designation. Finally reopen it in 
a+ mode and append a new employee record. Display the final content.'''

with open('employee.txt','w+') as f:
    f.write('Name-keerthi\n')
    f.write('Dept-IT\n')
    f.write('Salary-60000\n')
with open('employee.txt','r+') as f:
    content=f.read()
    print("original data:\n")
    print(content)
    updated_file=content.replace("Dept-IT","Dept-Finance")
    f.seek(0)
    f.write(updated_file)
    f.truncate()
with open('employee.txt','a+') as f:
    f.write('Name-sahithi\n')
    f.write('Dept-IT\n')
    f.write('salary-50000\n') 
    f.seek(0)
    print("Final Data:\n")
    print(f.read())

  



