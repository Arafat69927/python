# my_pro_list=[20.2, True, 'ARAFAT', 43476]
# # change = my_pro_list[1]
# # change = False
# # print(my_pro_list)
# print('Before:', my_pro_list)
# my_pro_list[-1]='just'
# print('after using the index method:',my_pro_list)
# print(len(my_pro_list))


# my_pro_list.append(24.25)
# my_pro_list.insert(1, False)
# print('this is append:', my_pro_list)
# print('this is insert:', my_pro_list)

# # tesk 
# num_pro_1 = [14,52,78,96,5,9]
# even_list = []
# Odd_list=[]

# for collect in num_pro_1:
#     if collect % 2 == 0:
#         even_list.append(collect)
#     else:
#         Odd_list.append(collect)

# print('evn:',even_list)
# print('odd:',Odd_list)


print('------------------------------------------')

new_list = [33,'Python',55,'Python','ARAFAT', True]
for removed_data in new_list:
    if removed_data == 'Python':
       new_list.remove(removed_data)
print(new_list)

print('--------------pop/clear/del/remove-----------------')

new_list_1 = [33,'Python',55,'Python','ARAFAT', True]
new_list_1.clear()
print('after using clear:', new_list_1)


new_list_2 = [33,'Python',55,'Python','ARAFAT', True]
print('before using pop:', new_list_2)
new_list_2.pop(1)
print('using pop:', new_list_2)


new_list_3 = [33,'Python',55,'Python','ARAFAT', True]
# del new_list_3[2]
# print('using del:', new_list_3)

for data in new_list_3:
    if data == 'Python':
        new_list_3.remove(data)
print('remove Python:', new_list_3)