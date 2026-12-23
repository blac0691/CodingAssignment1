# CodingAssignment1
Coding Assignment 1 - UMN Map + Dijkstras

# What it does:
    This is a program to find the shortest path based on edge weight from given halls on campus to other halls on campus. The program is implemented with Dijkstra's algorithm. Each node is either a hall or a path. Halls represent the main halls near the commons on East Bank. The paths represent common walking paths between these halls. All nodes and their respective edges are set up using my simple Node class, and the program then uses Dijkstras to find the shortest path between the selected start and end nodes. drawMap will then map out all of the nodes, and visualize the shortest path found through Dijkstra's. 

# To run:
    1. Ensure matplotlib is installed. To install it, enter "py -m pip install matplotlib" into command prompt/terminal
    2. Run the file with "py map.py". 
    3. Respond to the terminal/cmd prompt questions, you will be asked to enter a start hall and an end hall, both of which need to be from the provided list below in "List of halls". Ensure the input is all lowercase and is from that list. If it is not, the program will crash.
    4. The program should run, and after a short delay the shortest possible path will be drawn in red from start -> end. 
    Note: You can actually find the shortest path from any of the nodes, though the "path" nodes (non halls) are omitted from the list due to the naming inconvenience of them (e.g. Path1, amundson is a valid input) 

# List of halls:
    "kolthoff"
    "smith"
    "walter"
    "ford"
    "vincent"
    "tate"
    "amundson"
    "northrop"
