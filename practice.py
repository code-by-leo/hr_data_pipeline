
# #start here, office hours
# def median(data: list) -> float:
#     """
#     """
#     new_filtered = [ 1,3,5,7]
#     sorted_HR_values = sorted(new_filtered)
#     len_lst = len(len_lst)
#     #will check if the set of numbers in the list are even
#     if len(len_lst) % 2 == 0:
#         #calculating 2 index positions, 1st one calculates index of 2,divide length of list by 2 to get index position of 2 
#         index_pos_2 = int(len_lst/2)
#         #subtracting index_pos_1 from 1st one to get 2nd index
#         index_pos_1 = var_2 -1
#         #find median value by dividing the values of the two index position
#         median = sorted_HR_values[index_pos_2] / sorted_HR_values[index_pos_1]
#     # if index position is not even it will go through else
#     else: 
#         #dividing by 2 because its an odd list
#         index_pos = (len_lst - 1 ) / 2
#         #value will equal the index position check the value of the index
#         for i,value in enumarate(sorted_HR_values):
#             if i == index_pos:
#                 median = value

#print(median)

#chatgpt code below, we asked how we can improve it 
new_filtered = [ 1,3,5,7,3]
# returning length of list
len_lst = len(new_filtered)
# sorted list in ASC order
sorted_HR_values = sorted(new_filtered)
# apply calcs based on len_list
# if len_list is even, then ....
if len_lst % 2 == 0:
    # get two middle index_pos
    index_pos_2 = int(len_lst/2)
    index_pos_1 = index_pos_2 - 1
    # return and divide values of two middle index_pos to calc median
    median = sorted_HR_values[index_pos_2]/sorted_HR_values[index_pos_1]
# if len_list is odd, then ....
else:
    # return index_pos of median (middle value) in list
    index_pos = (len_lst - 1 ) / 2
    for i,value in enumerate(sorted_HR_values):
        if i == index_pos:
            # if i == index_pos, then return median
            median = value
print(median)

#code below is we wrote after chatgpt to fill in the blanks of what chatgpt did and what we did
# data
new_filtered = [ 1,3,5,7,3]
# returning length of list
len_lst = len(new_filtered)
# sorted list in ASC order
sorted_HR_values = sorted(new_filtered)
# apply calcs based on len_list
# if len_list is even, then ....
if len_lst % 2 == 0:
    # get two middle index_pos
    index_pos_2 = int(len_lst/2)
    index_pos_1 = index_pos_2 - 1
    # return and divide values of two middle index_pos to calc median
    median = (sorted_HR_values[index_pos_2] + sorted_HR_values[index_pos_1]) /2
# if len_list is odd, then ....
else:
    # return index_pos of median (middle value) in list
    index_pos = int((len_lst - 1 ) / 2)
    
    # can also access median this way
    #median = sorted_HR_values[index_pos]

    for i,value in enumerate(sorted_HR_values):
        if i == index_pos:
            # if i == index_pos, then return median
            median = value
print(median)

#end office hours

new_filtered = [ 1,3,5,7,3]
sorted_HR_values = sorted(new_filtered)
len_lst = len(new_filtered)
if len_lst % 2 == 0:
    index_pos_2 = int(len_lst/2)
    index_pos_1 = index_pos_2 - 1
    median = sorted_HR_values[index_pos_2]/sorted_HR_values[index_pos_1]
else:
    index_pos = (len_lst - 1 ) / 2
    for i,value in enumerate(sorted_HR_values):
        if i == index_pos:
            median = value

print(median)