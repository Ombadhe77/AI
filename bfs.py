
graph ={
    5:[3,7],
    3:[2,4],
    7:[8],
    4:[8],
    2:[],
    8:[]
    
}

#print(graph)

visited=[]
queue=[]

def bfs(graph,start):
    visited.append(start)
    queue.append(start)

    while queue:
        a= queue.pop(0)
        print(a)

    for n in graph[a]:
        if n not in visited:
            visited.append(n)
            queue.append(n)

bfs(graph,'5')

