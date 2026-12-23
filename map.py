from Node import Node
import matplotlib.pyplot as mat
import heapq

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
        "Path25": Node(24, 51, "Northrop Right Path"),
        "Path26": Node(21, 51, "Northrop Middle Path"),
        "Path27": Node(21, 16, "Smith Lower Middle Path")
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

def setupNeighbors():
    '''
    Purpose: Modifys nodeDict and sets up all neighbors with weighted edges
    Parameters:
        None
    Return Value:
        nodeDict (dict), Modified node dictionary with edges included
    '''
    nodeDict = setupNodes()
    addNeighbors(nodeDict["kolthoff"], nodeDict["Path1"], 1) 
    addNeighbors(nodeDict["kolthoff"], nodeDict["Path13"], 1)
    addNeighbors(nodeDict["smith"], nodeDict["Path2"], 1)
    addNeighbors(nodeDict["smith"], nodeDict["Path14"], 1)
    addNeighbors(nodeDict["walter"], nodeDict["Path3"], 1)
    addNeighbors(nodeDict["walter"], nodeDict["Path15"], 1)
    addNeighbors(nodeDict["walter"], nodeDict["Path15"], 1)
    addNeighbors(nodeDict["Path1"], nodeDict["Path14"], 2) ## kolthoff upper left -> smith lower left
    addNeighbors(nodeDict["Path2"], nodeDict["Path21"], 4) ## smith upper left -> walter/smith connector
    addNeighbors(nodeDict["Path21"], nodeDict["Path15"], 4) ## walter/smith connector -> walter lower left
    addNeighbors(nodeDict["Path3"], nodeDict["Path4"], 3) ## walter left -> walter upper left
    addNeighbors(nodeDict["Path4"], nodeDict["Path24"], 2) ## walter upper left -> northrop left
    addNeighbors(nodeDict["Path24"], nodeDict["Path26"], 1) ## northrop left -> northrop middle
    addNeighbors(nodeDict["Path26"], nodeDict["northrop"], 1) ## northrop middle -> northrop
    addNeighbors(nodeDict["Path26"], nodeDict["Path25"], 1) ## northrop middle -> northrop right
    addNeighbors(nodeDict["Path4"], nodeDict["Path8"], 1) ## walter upper left -> walter upper middle
    addNeighbors(nodeDict["Path3"], nodeDict["Path7"], 1) ## walter left -> walter middle path
    addNeighbors(nodeDict["Path15"], nodeDict["Path20"], 1) ## walter lower left -> walter lower middle
    addNeighbors(nodeDict["Path21"], nodeDict["Path22"], 2) ## Walter Smith Connector -> Tate Vincent Connector
    addNeighbors(nodeDict["Path2"], nodeDict["Path6"], 1) ## smith left -> smith middle
    addNeighbors(nodeDict["Path14"], nodeDict["Path27"], 1) ## smith lower left -> smith lower middle
    addNeighbors(nodeDict["Path1"], nodeDict["Path5"], 1) ## kolthoff left -> kolthoff middle
    addNeighbors(nodeDict["Path13"], nodeDict["Path19"], 1) ## kolthoff lower -> kolthoff lower middle
    addNeighbors(nodeDict["Path8"], nodeDict["Path12"], 1) ## walter upper middle -> walter upper right
    addNeighbors(nodeDict["Path7"], nodeDict["Path9"], 1) ## walter middle -> walter right
    addNeighbors(nodeDict["Path20"], nodeDict["Path18"], 1) ## walter lower middle -> walter lower right
    addNeighbors(nodeDict["Path6"], nodeDict["Path11"], 1) ## smith middle -> smith right
    addNeighbors(nodeDict["Path27"], nodeDict["Path17"], 1) ## smith lower middle -> smith lower right
    addNeighbors(nodeDict["Path5"], nodeDict["Path10"], 1) ## kolthoff middle -> kolthoff right
    addNeighbors(nodeDict["Path25"], nodeDict["Path12"], 2) ## northrop right -> walter upper right
    addNeighbors(nodeDict["Path12"], nodeDict["Path9"], 3) ## walter upper right -> walter right
    addNeighbors(nodeDict["Path9"], nodeDict["tate"], 1) ## walter right -> tate
    addNeighbors(nodeDict["tate"], nodeDict["Path18"], 1) ## tate -> walter lower right
    addNeighbors(nodeDict["Path18"], nodeDict["Path22"], 4) ## walter lower right -> Tate Vincent Connector
    addNeighbors(nodeDict["Path22"], nodeDict["Path11"], 4) ## Tate Vincent Connector -> smith right
    addNeighbors(nodeDict["Path11"], nodeDict["vincent"], 1) ## smith right -> vincent
    addNeighbors(nodeDict["vincent"], nodeDict["Path17"], 1) ## vincent -> smith lower right
    addNeighbors(nodeDict["Path17"], nodeDict["Path10"], 2) ## smith lower right -> kolthoff upper right
    addNeighbors(nodeDict["Path10"], nodeDict["ford"], 1) ## kolthoff upper right -> ford
    addNeighbors(nodeDict["ford"], nodeDict["Path16"], 1) ## ford -> kolthoff lower right
    addNeighbors(nodeDict["Path16"], nodeDict["Path23"], 15) ## kolthoff lower right -> amundson left
    addNeighbors(nodeDict["Path23"], nodeDict["amundson"], 1) ## amundson left -> amundson
    addNeighbors(nodeDict["Path19"], nodeDict["Path16"], 1) ## kolthoff lower middle -> kolthoff lower right
    return nodeDict

def findShortestPath(nodeDict, start, target):
    '''
    Purpose: 
        Find the shortest path from nodeDict[start] -> nodeDict[target]. This is an implementation of Dijkstras. 
    Parameters:
        nodeDict (dict): dictionary of nodes alongside their neighbors for the function to draw a graph of
        start (str): Key string for our node to begin our search at
        target (str): Key string for our node we want to end our search at, end of our path
    Return Value:
        None
    '''
    startNode = nodeDict[start]
    targetNode = nodeDict[target]
    toVisit = [(0, startNode, None)]
    visitedNodes = {}
    while toVisit:
        cost, currentNode, fromNode = heapq.heappop(toVisit)
        if currentNode in visitedNodes:
            continue
        visitedNodes[currentNode] = [fromNode, cost]
        if currentNode == targetNode:
            return findShortestPathHelper(targetNode, visitedNodes)
        for neighbor, weight in currentNode.getNeighbors():
            if neighbor not in visitedNodes:
                heapq.heappush(toVisit, (weight + cost, neighbor, currentNode))
    return [], float("inf")

def findShortestPathHelper(currentNode, visitedNodes):
    '''
    Purpose: 
        Takes the visitedNodes dictionary and pulls the shortest path out of it using currentNode (last node in our path back to first, and then flipping list). Helper for our findShortestPath method.
    Parameters:
        currentNode (Node): Node we finished Dijkstra's at
        visitedNodes (dict): Dictionary with the nodes visited during Dijkstra's
    Return Value:
        shortestPath (list): List of our shortest calculated path, from start -> target
        cost (int): Total cost of our shortestPath
    '''
    cost = visitedNodes[currentNode][1]
    shortestPath = []
    while currentNode is not None:
        shortestPath.append(currentNode)
        fromNode = visitedNodes[currentNode][0]
        currentNode = fromNode
    return shortestPath[::-1], cost

def drawMap(nodeDict, start, end):
    '''
    Purpose: Plots the map of campus based on the nodes provided, after a 1 second delay it will draw the shortest path in 0.5s intervals
    Parameters:
        nodeDict (dict): Dictionary of nodes alongside their neighbors for the function to draw a graph of
        start (str): Name of the hall to start at. Lowercase, without the "hall" afterwards (e.g. "amundson")
        end (str): Name of the hall to end at. Lowercase, without the "hall" afterwards (e.g. "amundson")
    Return Value:
        None
    '''
    halls = ["kolthoff", "smith", "walter", "ford", "vincent", "tate", "amundson", "northrop"]
    mat.xlim(0, 60)
    mat.ylim(0, 60)
    for key, node in nodeDict.items():
        for neighbor, weight in node.getNeighbors():
            mat.plot([node.getX(), neighbor.getX()], [node.getY(), neighbor.getY()], color="black")
        if key in halls:
            mat.scatter(node.getX(), node.getY(), color="black", s=60)
        else:
            mat.scatter(node.getX(), node.getY(), color="blue")
    mat.show(block=False)
    mat.pause(1)
    shortestPath, cost = findShortestPath(nodeDict, start, end)
    for i in range(len(shortestPath) - 1):
        currentNode = shortestPath[i]
        nextNode = shortestPath[i + 1]
        mat.plot([currentNode.getX(), nextNode.getX()], [currentNode.getY(), nextNode.getY()], color="red")
        mat.show(block=False)
        mat.pause(0.5)
    print(f'Shortest path cost: {cost}')
    mat.show()
    
if __name__ == "__main__":
    graph = setupNeighbors()
    print(f'List of halls to select from: \n"kolthoff"\n"smith"\n"walter"\n"ford"\n"vincent"\n"tate"\n"amundson"\n"northrop"')
    start = input("Please enter start hall (lowercase, from the provided list, e.g. amundson): \n")
    end = input("Please enter a hall to end at (lowercase, from the provided list): \n")
    if start in graph and end in graph:
        drawMap(graph, start, end)
    else:
        print("Invalid input, ensure halls are lowercase and from the provided list")

    
    

