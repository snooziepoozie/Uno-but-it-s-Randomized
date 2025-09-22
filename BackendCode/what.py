# enter a file name and find it in the current directory

myFile = input("Enter file name:")

infile = open(myFile, 'r')

print(infile.readline())

infile.close()

