graph={
    'A':['B','C'],
    'B':['A','D'],
    'C':['A','D'],
    'D':['B','C']
}

print("Graph") # print the graph 

for node in graph: # using the for loop print the graph iterate the child in the tree
    print(node,"->",graph[node])
    
