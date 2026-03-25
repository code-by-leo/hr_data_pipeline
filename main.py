#Leomary Rodriguez

def clean_heartrate_data(data: list) -> tuple:
    """
    Clean raw heart-rate data by removing malformed or impossible values.
    """
    #defining variables where the list of values will be in 
    clean_data = []
    missing_values = []
    #creating a loop 
    for item in data: 
        #figure out the condition
        #print("BEFORE ",item) to see it in the terminal
        stripped_item = item.strip()
        #print("AFTER ", stripped_item)to see it in the terminal
        if stripped_item.isdigit():
            #final_number = int(stripped_item)
            #use/call the append method to replace new cleaned number 
            clean_data.append(int(stripped_item))
        else:
            missing_values.append(item)
    print(clean_data)
    print(missing_values)
    return (clean_data, missing_values)


    #creating a for loop to look at each string in the list for cleaning
    #using .strip() to look at both ends of each string to delete spaces and \n
    # print(data)
    # for heart_rate in data:
        #strip() removes blank spaces and \n, \t, \r source: claude
        # cleanhr = heart_rate.strip()
        #used claude to determine the function that can show me if something is a digit. found .isdigit()
        #validating that a string is a valid digit
        # if cleanhr.isdigit():
        #     print("is a digit")
        # else: 
        #     print("is not a digit")
        
        #need a cleaned_list and removed_list functions 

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
    data = [ 1,3,5,7,3]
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


def run(file: str):
    """
    Process heart rate data from the a file by cleaning and
    calculating summary statistics. Print out final values.

    Args:
        filename (str): The path to the data file (e.g., 'data/phase0.txt').

    Returns:
        float, float, float: You will return the average, median, and range.
    """
    data = []

    # open file using file I/O and read it into the `data` list
    doc = open(file)
    #using readlines to read what is in each line of the files 
    data = doc.readlines()
    #closing the file after finish reading it
    doc.close() 

    # Use `clean_heartrate_data` to clean the data and remove invalid entries
    cleaned_list, removed_values = clean_heartrate_data(data)
    #^ did this in class, this was the tuple being called from the 1st function 

    # calculate the average, median, and range of this file using the functions you've wrote
    avg_hr = average(cleaned_list)
    med_hr = median(cleaned_list)
    ran_hr = range(cleaned_list)
    #^ we defined cleaned_list in class
       
    # print out your data quality measure to the console
    print(cleaned_list)
    print(removed_values)

    # print out your descriptive statistics to the console
    print(avg_hr)
    print(med_hr)
    print(ran_hr)

if __name__ == "__main__":
    run("data/phase0.txt")
    run("data/phase1.txt")
    run("data/phase2.txt")
    run("data/phase3.txt")
