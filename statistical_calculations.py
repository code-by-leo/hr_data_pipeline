def average(data: list) -> float:
    """
    Calculate average of a list of integers using a for-loop. Assumes data is clean.
    """
    #initialize a value, the sum has to equal something
    sum = 0
    count = len(data)

    for number in data:
        sum = number + sum
    return sum / count 

#start here, office hours
def median(data: list) -> float:
    """
    """
    data = [1,3,5,7,3]
    sorted_HR_values = sorted(data)
    len_lst = len(data)
    if len_lst % 2 == 0:
        index_pos_2 = int(len_lst/2)
        index_pos_1 = index_pos_2 - 1
        median = (sorted_HR_values[index_pos_2] + sorted_HR_values[index_pos_1]) / 2
    else:
        index_pos = (len_lst - 1 ) / 2
        for i,value in enumerate(sorted_HR_values):
            if i == index_pos:
                median = value
    return median

#end office hours

def range(data: list) -> float:
    """
    """
    return max(data) - min(data)



def rolling_avg(data: list, k: int) -> float:
    """
    CHALLENGE FUNCTION (Optional)
    """
    pass

def variance(data: list):
    mean = average(data) 
    difference = []
    for val in data:
        difference.append(val - mean) 
    print(difference)
    square = []
    for val in difference:
        square.append(val * val)
    print(square)

    var = average(square)
    print(var)

    sqrt = var ** .5
    print(sqrt)

    return sqrt

#variance([1,2,4,5,6])