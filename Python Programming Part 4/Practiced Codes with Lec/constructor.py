# uses __init__ method to initialize the object

class student:
    def __init__(self,name,cgpa):
        self.name = name
        self.cgpa = cgpa
        #print("Consrtuctor was called...")

stud1=student("Rahul",7.9)
stud2=student("vss",10)
stud3=student("Shradha",9.5)

print(f'{stud1.name},{stud1.cgpa}')
print(f'{stud2.name},{stud2.cgpa}')
print(f'{stud3.name},{stud3.cgpa}')