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