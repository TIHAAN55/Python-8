list= ["Apple", "Guava", "Mango", "Banana", "Kiwi"]

print("Length of list: ", len(list))
print("First Element: ", list[0])
print("Last Element: ", list[-1])

list.append('Papaya')
print("updated list: ", list)

list.remove('Guava')
print("Updated List: ", list)

list.sort()
print("Sorted list: ", list)

list.pop(1)
print("Updated list: ", list)

list.reverse()
print("Reversed list: ", list)

print("Multiplied list: ", list*2)

list = list[:4]
print("Sliced list: ", list)

list.clear()
print("Updated list: ", list)