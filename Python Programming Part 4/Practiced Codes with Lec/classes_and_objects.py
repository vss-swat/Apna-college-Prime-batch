class student:
    subject="Python"
    college="ABC"

a=10
stud1=student()
print(stud1)  # Output is:- <__main__.student object at 0x0000029EA39086E0>
                # that is it gives the memory address of the student class
#similarly we can also write for stud2
stud2=student()
print(stud2)     # output is:- <__main__.student object at 0x000001E804CAC550>

print(stud1.subject,stud1.college)
print(stud2.college)