# f = open("sample.txt","r") # runs file object

#data = f.read()
#print(type(data))  # we can also do the - print(data) here as well

"""
data = f.readline() # reads the data line by line
print(data)
# to print the second line as well, we can simply repeat the code
data = f.readline() # reads the data line by line
print(data)
"""

#--------------------------------------------------------------------------

# to write in the file, we can use the 'write()' function as follows 
f = open("sample.txt","w")
f.write("Text to overwrite \nThe complete data.") # Here, the entire data/text in the file will be overridden

f = open("sample.txt","r") # runs file object   #Just wrote it to display it here too, but no need if we just directly wanna change and check
data = f.read()                                       #check in the original file without displaying it here.
print(data) 

f.close()