class employee:
    start_time="10 am"
    end_time="6 pm"

    def change_time(self, new_end_time):
        self.end_time = new_end_time

class teacher(employee):
    def __init__(self,subject):
        self.subject= subject

class AdminStaff(employee):
    def __init__(self,role):
        self.role = role

'''  
t1= teacher("Math")
print(t1.subject, t1.start_time,t1.end_time) #before the change_time definition

t1.change_time("5 pm")
print(t1.subject, t1.start_time,t1.end_time) # after changing the end time in the change_time
'''

# now to run the AdminStaff part as well
staff_1= AdminStaff("Manager")
print(staff_1.role, staff_1.start_time, staff_1.end_time)