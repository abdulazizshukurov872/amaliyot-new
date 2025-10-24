1.
dict1={'brand':'Toyota', 'year': 2020, 'color': 'red'}
print(dict1)
2.
print(dict1.get("brand"))
3.
print(dict1.get("home"))
4.
dict1.update({"color":"red"})
print(dict1)
5.
del dict1["year"]
print(dict1)
6.
dict1.pop('color')
print(dict1)
7.
dict1.popitem()
print(dict1)
8.
dict2={'brand':'BYD','Year':2020,'Color':'blac'}
for key in dict2:
    print(key)
9.
for values in dict2.values():
    print(values)
10.
for items in dict2.items():
    print(items)
11.
dict3={1: {'brand': 'BMW', 'year': 2021}, 2: {'brand': 'Audi', 'year': 2022}}
print(dict3)
12.
dict4={'name':'Abdulaziz',}
dict4.update({'yil':2008})
print(dict4)
13.
dict4.copy()
print(dict4)
15.
dict4.clear()
print(dict4)
18.
dict5={'name':'abd'}
print(dict5.fromkeys('ism','javohir'))


