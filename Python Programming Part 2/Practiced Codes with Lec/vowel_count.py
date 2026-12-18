# to count the number of vowel in the word 'artificial' and "Artificial Intelligence"

vow=["A","E","I","O","U","a","e","i","o","u"]

w1="artificial"
w2="Artificial Intelligence"

count=0

for ch in w1:
    if(ch=='a' or ch=='e'or ch=='i'or ch=='o'or ch=='u' ):   #key logic ig
        count +=1

print("For w1 number of vowels are: ",count)
