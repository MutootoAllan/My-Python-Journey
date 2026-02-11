# # colors = ['blue', 'yellow', 'green']
# # print(colors[-1])
# # print(colors[1])
# # print(colors[2])
# # # acessing an item in a list
# # if 'yellow' in colors:
# #   print(f'you have a good tastste in {colors[1]} ')
  
# # acessing all items in a list
# # using for loop
# colors = ["purple", "green", "magenta"]
# # for color in colors:
# #   print(color)
# # while loop
# # i = 0
# # # i stands for index
# # while i < len(colors):
# #   print(f"{i}. {colors[i]}")
# #   i += 1


# # LISTS METHODS
# # .append
# # colors.append("blue")
# # print(colors)

# # # .extend
# # colors.extend([1])
# # print (colors)

# # # .insert
# # colors.insert(2,'hi')
# # print(colors)

# # # pop
# # colors.pop()
# # print (colors)

# # # remove
# # colors.remove('blue')
# # print(colors)

# # # clear
# # # colors.clear()
# # # print (colors)

# # # index
# # colors.index('green')
# # print(colors)

# # count
# colors.count('green')
# print(colors)

# # reverse
# colors.reverse()
# print(colors)

# # sort
# colors.sort()
# print(colors)

# # join
# words = [ 'have', 'been', 'learning', 'lists']

# print(' good' .join(words))



# list slicing


# #  list comprehension
# [____for___in___]
numbers = [1,2,3,4,5]
doubled_numbers = []

for num in numbers:
  doubled_number = num * 2
  doubled_numbers.append(doubled_number)
  
print(doubled_numbers)

name = "allan"
upper_case = [char.upper() for char in name]
print(upper_case)
  
# nested list
coords = [[1,2,3], [4,5,6], [7,8,9]]
for num in coords:
  for cord in num:
    print(cord)