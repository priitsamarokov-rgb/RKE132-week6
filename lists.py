import random


# item1 = "Apples"
# item2 = "Bread"
# item3 = "Milk"
# item4 = "Eggs"

shopping_list = ["apples", "Bread", "Cheese", "Milk", "Eggs", "Butter", "Cheese"]

# print(shopping_list[1])

shopping_list[1] = "Bananas"
#len()
print(f"We have {len(shopping_list)} items on the list.")

#append()
# shopping_list.append(["Flour", "Sugar", "Carrots"])

#extend()
shopping_list.extend(["Flour", "Sugar", "Carrots"])

#remove()
#shopping_list.remove("Cheese")

# for item in shopping_list.copy():
#     if item == "Cheese":
#         shopping_list.remove(item)

#count()
# n = shopping_list.count("Cheese")

# print(f"There are {n} cheese items on the list.")

#index()
# apple_index = shopping_list.index("apples")
# shopping_list[apple_index] = "bananas"
# print(f"You can fint apples at {apple_index}") 


#item in
# found = "Milk" in shopping_list

# for item in shopping_list:
#     if item == "soy Milk":
#         found = True
#         break

# if found:
#     print("Milk is already on the list.")
# else:
#     print("There is no soy milk on the list.")


#sort()

# print(shopping_list)

# shopping_list.sort(reverse=True)

# print(shopping_list)


#reverse()

# print(shopping_list)

# shopping_list.reverse()

# print(shopping_list)


#random()

random_item = random.choice(shopping_list)

print(random_item)


   
# print(f"We have {len(shopping_list)} items on the list.")



# for item in shopping_list:
#     print(item)