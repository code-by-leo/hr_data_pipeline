#Leomary Rodriguez
import data_cleaning as clean
import statistical_calculations as stats
import lineplot as plot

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
    cleaned_list, removed_values = clean.clean_heartrate_data(data)
    #^ did this in class, this was the tuple being called from the 1st function 

    # calculate the average, median, and range of this file using the functions you've wrote
    avg_hr = stats.average(cleaned_list)
    med_hr = stats.median(cleaned_list)
    ran_hr = stats.range(cleaned_list)
    #^ we defined cleaned_list in class
    
    plot.create_lineplot(cleaned_list)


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

    
