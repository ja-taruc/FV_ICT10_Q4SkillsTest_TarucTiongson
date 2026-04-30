from pyscript import document, display
import numpy as np
import matplotlib.pyplot as plt

# List of days and counts of abcenes.
my_counts = [0, 0, 0, 0, 0]
my_days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']

def sample_numpy(e):
    # Get emelent by id clears the page
    document.getElementById('output').innerHTML = ""

    # this gets the day and the number of abcensens
    day_index = int(document.getElementById('day-pick').value)
    new_number = int(document.getElementById('num-absent').value)

    # changes the count for the day
    my_counts[day_index] = new_number

    # Makes them into arrays
    x = np.array(my_days)
    y = np.array(my_counts)

    # Draws the graph
    fig, ax = plt.subplots()
    ax.plot(x, y, marker='o', color='#0A4C86')
    ax.set_title("Student Absences")
    
    # shows the grap
    display(fig, target="output")