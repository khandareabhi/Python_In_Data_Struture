graph={
    'A':['B','C'],
    'B':['A','D'],
    'C':['A','D'],
    'D':['B','C']
}

print("Graph") # print the graph 

for node in graph:
    print(node,"->",graph[node])
    
