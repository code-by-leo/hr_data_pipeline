import matplotlib.pyplot as plt

def create_lineplot(numbers: list):
    fig, ax = plt.subplots()
    ax.plot(numbers)
    plt.show()

create_lineplot([2,5,6,70,3])