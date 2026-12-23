from Node import Node
import matplotlib.pyplot as mat

def setupNodes():
    '''
    Purpose: Initializes all nodes for halls/paths
    Parameters:
        None
    Return Value:
        mapNodes (dict), dictionary of all nodes within the map
    '''
    mapNodes = {
        "kolthoff": Node(18, 10, "Kolthoff Hall"),
        "smith": Node(18, 18, "Smith Hall"),
        "walter": Node(18, 38, "Walter Library"),
        "ford": Node(25, 10, "Ford Hall"),
        "vincent": Node(25, 18, "Vincent Hall"),
        "tate": Node(25, 38, "Tate Labratory of Physics"),
        "amundson": Node(52, 10, "Amundson Hall"),
        "northrop": Node(21, 53, "Northrop"),
        "Path1": Node(19, 12, "Kolthoff Left Path 1"),
        "Path2": Node(19, 20, "Smith Left Path 1"),
        "Path3": Node(19, 40, "Walter Left Path 1"),
        "Path4": Node(19, 46, "Walter Upper Left Path 1"),
        "Path5": Node(21, 12, "Kolthoff Middle Path 2"),
        "Path6": Node(21, 20, "Smith Middle Path 2"),
        "Path7": Node(21, 40, "Water Middle Path 2"),
        "Path8": Node(21, 46, "Walter Upper Middle Path 2"),
        "Path9": Node(24, 40, "Walter Right Path 3"),
        "Path10": Node(24, 12, "Kolthoff Right Path 3"),
        "Path11": Node(24, 20, "Smith Right Path 3"),
        "Path12": Node(24, 46, "Walter Upper Right Path 3"),
        "Path13": Node(19, 8, "Kolthoff Lower Left Path 1"),
        "Path14": Node(19, 16, "Smith Lower Left Path"),
        "Path15": Node(19, 36, "Walter Lower Left Path"),
        "Path16": Node(24, 8, "Kolthoff Lower Right Path"),
        "Path17": Node(24, 16, "Smith Lower Right Path"),
        "Path18": Node(24, 36, "Walter Lower Right Path"),
        "Path19": Node(21, 8, "Kolthoff Lower Middle Path"),
        "Path20": Node(21, 36, "Walter Lower Middle Path"),
        "Path21": Node(19, 28, "Walter Smith Connector"),
        "Path22": Node(24, 28, "Tate Vincent Connector"),
        "Path23": Node(50, 8, "Amundson Left Path"),
        "Path24": Node(19, 51, "Northrop Left Path"),
        "Path25": Node(24, 51, "Northtrop Right Path"),
        "Path26": Node(21, 51, "Northtrop Middle Path")
    }
    return mapNodes

def addNeighbors(node1, node2, weight):
    '''
    Purpose: Connects two nodes together and creates an edge with a weight
    Parameters:
        node1: First node to be connected (Node)
        node2: Second node to be connected (Node)
        weight: Weight of the edge between the two nodes (int, >= 1)
    Return Value:
        None
    '''
    node1Neighbors = node1.getNeighbors()
    node2Neighbors = node2.getNeighbors()
    for neighbors in node1Neighbors:
        if node2 in neighbors:
            return
    node1Neighbors.append([node2, weight])
    node2Neighbors.append([node1, weight])

def drawMap():
    '''
    Purpose: Plots the map of campus based on the nodes provided
    Parameters:
        None
    Return Value:
        None
    '''
    mat.xlim(0, 60)
    mat.ylim(0, 60)
    nodeDict = setupNodes()
    for node in nodeDict.values():
        mat.scatter(node.getX(), node.getY())
    mat.show()

if __name__ == "__main__":
    drawMap()
    

