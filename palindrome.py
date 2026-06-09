list1=[1,2,1]#agar koi number ka reverse usi number ke baraber hai to wooo palindrome number hoga 
list2=["r","a","c","a","r","t"]
copy_list=list1.copy()
copy_list.reverse()
if(copy_list==list1):
    print("it is palindrome")
else:
    print("not palindrome")
# WAP to count the number of student with the "A" grade in the following tuple
student=("c","d","a","a","b","b","a")
print(type(student))
print(student.count("a"))
#store the above value in the list and sort them
list=["c","d","a","a","b","b","a"]
list.sort()
print(list)


