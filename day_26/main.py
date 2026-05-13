list_old = [1,2,3]
new = [n + 1 for n in list_old]

name= "alla"
''' works for list, range, string, tuple'''
name_letters = [n for n in name]
print(name_letters) #['a', 'l', 'l', 'a']

new_double = [n * 2 for n in range(1,5)]#
print(new_double) #[2, 4, 6, 8]


names = ["Alex", "Beth", "Caroline", "Dave", "Eleonor", "Freddie"]
short_names = [name for name in names if len(name) <5 ]

upper_names = [name.upper() for name in names if len(name) >5 ]
print(short_names, upper_names) #['Alex', 'Beth', 'Dave'] ['CAROLINE', 'ELEONOR', 'FREDDIE']



'''Task'''
with open("file1.txt", "r") as file:
    content = file.read()
    string_list = content.split()
    numbers = [int(n) for n in string_list]

with open("file2.txt", "r") as file2:
    content2 = file2.read()
    string_list2 = content2.split()
    numbers2 = [int(n) for n in string_list2]

print(numbers)
print(numbers2)

result = [num for num in numbers if num in numbers2]

print(result)