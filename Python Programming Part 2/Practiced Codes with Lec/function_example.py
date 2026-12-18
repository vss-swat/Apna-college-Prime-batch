# function that takes 3 inputs(has 3 parameters) and returns its average

def avg(a,b,c):   #function def
    avg= (a+b+c)/3
    return avg

#function calling
# method 1
ans=avg(1,2,3)
print(ans)

# method 2
print(avg(7,8,9))


# Q- to put a default value as a parameter

def sum(a, b=3):  # NOTE: ALWAYS WRITE THE NONE DEFAULT ARGUMENT(PARAMETER VARIABLE IG) FIRST 
                  #AND THEN THEN DEFAULT ARGUMENT IN CASE OF WRITING THE DEFAULT ARGUMENT IF ANY
    s = a+b
    return s

# case 1
print(sum(5))

#case 2
print(sum(2,7))