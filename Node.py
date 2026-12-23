class Node:
    def __init__(self, x, y, name):
        '''
        Purpose: Creates a new node to be used in roughly mapping the UMN campus
        Parameters:
            x: x position to be used in visually mapping the graph (int, positive)
            y: y position to be used in visually mapping the graph (int, positive)
            name: Either a building name or a path number (str)
        Return Value:
           None
        '''
        self.x = x
        self.y = y
        self.name = name
        self.connections = []

    def getX(self):
        return self.x

    def getY(self):
        return self.y

    def getName(self):
        return self.name

    def getConnections(self):
        return self.connections