class student:
    def __init__(self,name,cgpa):
        self.name = name
        self.cgpa = cgpa
        
    def get_cgpa(self):    
        return(self.cgpa)

stud1=student("Rahul",7.9)
stud2=student("vss",10)
stud3=student("Shradha",9.5)

print(stud1.get_cgpa())
print(stud2.get_cgpa())