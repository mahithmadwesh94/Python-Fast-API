print('Hello Word!')


"""
Mult-line Comment
"""

'''
Mult-line Comment
'''


total = 50
item = 15
purchse = item * 0.03

remaining = total - item - purchse
print(remaining)



"""
String formatting
"""

first_name = "John"
last_name = "Doe"
sentence = "Hi {} {}"
print(sentence.format(first_name, last_name))

print(f"Hi {first_name} {last_name}. I hope you are learning!")

input_name = input("Enter your name: ")
days = input("Enter how many days before your birthday: ")

print(f" Hi {input_name} you only have {round(int(days)/7,2)} week before your birthday")



"""
Lists
"""

my_list = [1, 2, 3, 4, 5]
print(my_list)
my_list.append(6)
print(my_list)
my_list.remove(4) #Element to be removed
print(my_list)
my_list.sort()
print(my_list)
my_list.pop(1) #index of removal
print(my_list)


"""
Sets and Tuples
"""

