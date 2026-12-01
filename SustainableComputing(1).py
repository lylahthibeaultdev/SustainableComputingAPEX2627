#!/usr/bin/env python
# coding: utf-8

# Heat in Sustainable Computing
# 2026-27 Honors APEX Thesis by Lylah Thibeault
# 
# **Purpose:**
# This program implements algorithms intentionally designed several ways with different aspects in mind, each prioritizing either traditional algorithmic efficiency/time complexity or developed in a way that may be less efficient, but impelements aspects of "green" computing, as outlined by the green algorithms initiative, and with technical implementation supplied from other sources.
# 
# By testing the runtime, actual computer (hardware) temperature, and estimated carbon emissions supplied by the code-carbon tool, we will be supplied with an interesting data set comparing the actual output and differences in efficiency for each algorithm with these different aspects prioritized. These algorithms have been chosen as they are able to be implemented simply enough to keep data and findings straightforward, while also having applications to LLM research because these search aglorithms (DFS, BFS) are utilized, or are the basis of search algorithms used in AI in order to train and adapt with the central idea of "searching" for possible paths for a problem solution in an efficient manner.
# 
# Currently, the priority has been placed on LLM algorithms to be as efficient as possible, in order to create the most powerful and useful models. However with the rapid development and adoption of AI, we've quickly began to see the environmental implications of suppporting these models. The aim of this project is to study the handoffs of either prioritizing technical efficency or energy efficiency, and how those two aspects interact with each other, as well as investigating energy efficiency on the scale of hardware (computer temp) vs the larger scale of estimated carbon emissions. 
# 
# The scale of this project does not reach the scope of hardware utilized, or algorithms run to uphold LLM architecture, but is aimed to study the aspects of green computing as it emerges and use this data to envision the large scale application of these findings. 
# 
# This experiment may be repeated using the UMass CIS Cluster Machine in order to show with scale to a larger dataset, and different hardware.
# 
# **Outline:**
# 
# Data collected:
# - estimated carbon emissions *from code carbon
# - runtime
# - computer temp
# also includeed:
# - time complexity
# 
# Algorithms:
# DFS
# BFS
# 
# chosen for similar results (both traversing a graph, different efficiency to start) different implementations: lists and queues etc. does that matter if not including that in data?
# 
# Green algorithm differences:
# 

# **Initialize Data**

# In[1]:


get_ipython().run_cell_magic('capture', 'cap', 'import random\nimport time\nfrom collections import deque\nfrom codecarbon import EmissionsTracker\nimport psutil\nimport threading\n')


# PSEUDOCODE:
# save initial temperatures in a list (print to file)
# copy list to final list
# 
# while function is running
#     for each sensor
#         if current temp > item in list
#         update temp
# print 
# for each item in the list, subtract start from final to find the difference 
# print changes

# PS 2:
# initialize start list
# for i, entry in enumerate(entries):
#     list[i] is current temp
# 
#     
# initialize update list (copy start list)
# while function is running
#     for i, entry in enumerate(entries):
#         if current temp > list[i]
#         list[i] = current temp
#         
# once done
# initialize delta list
# for i in range size of list
#     find difference of start and max
#     delta[i] = differnce
# 
# for i entry in enumerate(entries):
#     print entry.label
#     start: start[i]
#     max: max[i]
#     difference: delta[i]
# 

# **Algorithm 1: DFS**

# In[2]:


def DFS(graph, u, visited):
#STATUS: working?? prob
#input: graph (adjacency list, visited, starting node)
#updated to not be recursive because of recursion crash -_-
        visited.add(u)
        stack = [u]

        while stack:
            n = stack.pop()
            for v in graph[n]:
                if v not in visited:
                    visited.add(v)
                    stack.append(v)


# In[3]:


def DFS_GREEN(graph, u, visited):
    #green changes: 
    visited[u] = 1 #visited is now a bytemap
    stack = [0] * len(graph) #green: pre-allocating memory
    stack[0] = u
    top = 0

    while top >= 0: #green: swaps recursion for iteration
        n = stack[top]
        top -= 1
        for v in graph[n]:
            if not visited[v]:#green: visited becomes a bytearray
                visited[v] = 1
                top += 1
                stack[top] = v


# **Algorithm 2: Breadth First Search**

# In[4]:


def BFS(graph, u, visited):
#STATUS: WORKING??!! :))
    visited.add(u) 
    queue = deque([u])

    while queue:
        n = queue.popleft()
        for i in graph[n]:
            if i not in visited:
                queue.append(i)
                visited.add(i)


# In[5]:


def BFS_GREEN(graph, u, visited):
    visited[u] = 1
    queue = [0] *len(graph) #green: pre-allocating memory and pointers for less searching
    queue[0] = u
    front = 0
    back = 1

    while front < back:
        n = queue[front]
        front += 1
        for v in graph[n]:
            if not visited[v]:
                visited[v] = 1
                queue[back] = v
                back += 1


# **Methods**

# In[6]:


def pullTemp(stop_event):
#STATUS: working, nee dto implemetn
    temps = psutil.sensors_temperatures()
    start = []

    for name, entries in temps.items():
        for i, entry in enumerate(entries):
            start.append(entry.current)

    update = start.copy()
  ##########run while thread runs  
    while not stop_event.is_set():
        temps = psutil.sensors_temperatures()
        i = 0
        for name, entries in temps.items():
            for entry in entries:
                if entry.current > update[i]:
                    update[i] = entry.current
                i += 1
        stop_event.wait(1.0)
######################    
    delta = update.copy()
    for i in range(len(delta)):
        delta[i] -= start[i]
    #THIS WORKS UP TO HERE
    #print to file with sensor name, start, max, difference
    i = 0
    for name, entries in temps.items():
        for entry in entries:
            #########write to file
            f.write(f"sensor: {entry.label or name}--------------\nstart temp: {start[i]} max temp: {update[i]} change in temp: {delta[i]}")
            i += 1


# In[7]:


def initializeGraph(nodes, edgeNum):
#STATUS: working! :)
#for size n, with list of edges, generates an undirected graph, returns 
#adjacency list: for each node in graph g, what nodes are adjacent to it
#generate edges
    max_edges = nodes * (nodes - 1) // 2
    if edgeNum > max_edges:
        edgeNum = max_edges
    edges = []
    adjacent = [[] for _ in range(nodes)]

    #1: make sure there is an edge for each node
    for i in range(nodes):
        if len(adjacent[i]) == 0:
            u = random.randrange(0,nodes)
            #while edge points to itself or edge already exists make a new u
            while u == i or u in adjacent[i]:
                u = random.randrange(0,nodes)
            edges.append([i, u])
            adjacent[i].append(u)
            adjacent[u].append(i)
    #2: create new edges until edgeNum is fulfilled
    while len(edges) < edgeNum:
        u = random.randrange(0,nodes)
        v = random.randrange(0,nodes)
        #while edge points to itself or edge already exists make a new v
        while u == v or u in adjacent[v]:
            u = random.randrange(0,nodes)
        edges.append([u, v])
        adjacent[u].append(v)
        adjacent[v].append(u)
    #4: return the adjacency to work with as the completed graph
    return adjacent


# In[8]:


def runMethod(alg, graph, green):
    #STATUS: working I think????
#method for experiment run
#alg: DFS, DFSG, BFS, BFSG
#graph size
#green: bool to decide what visited is set/bytearray
    emissions = EmissionsTracker(measure_power_secs=1,output_methods=[],log_level="error")
    graphSize = len(graph)
    if green:
        visited = bytearray(graphSize) 
    if not green:
        visited = set() #initialize visited as empty
    #possibly write to temperature file with alg name and graph size
    emissions.start()
    startTime = time.time()
    for i in range(1):
        alg(graph, 0, visited)
    endTime = time.time()
    emissionsEstimate = emissions.stop()

    runTime = endTime - startTime
    f.write(f"runtime : {runTime} s\n")
    f.write("change in temperature: degrees\n")
    f.write(f"estimated emissions: {emissionsEstimate} kg CO2\n")


# changes made for green versions:
# 
# In both DFS and BFS, the original methods/functions pass the visited "list" as a set. I originally wrote visited as a standard list, but updated to a set to keep time complexities even, as a set removes the cost of searching the entire standard list to see if an item is there. Then in the updated green versions, visited is changed to a bytearray for less memory usage in line with the Green Algorithms initiative. 
# 
# In DFS, the original recursive call for the function is replaced with an iterative while loop, and implements a stack that has memory pre-allocated. Iteration is technically more efficient when looking through the frame of green coding. Similarly, in BFS, the queue has preallocated size and includes markers for the start and end of the queue to swiftly traverse it.
# 
# note about recursion:
# efficiency matters/shows up more on very large scale programs where energy consumption is large compared to an individual developer (I was confused why recursion wasn't seen as the more efficient method in GAI)

# In[9]:


#for each graph generated, run  DFS and BFS tracking runtime, code carbon, and temperature

#TEMPLATE
#visited = [] #set visited to empty
#start tracking time
#track temp before
#run code carbon? (in method possibly)
#DFS
#end tracking time
#track after temp

#visited = [] #set visited to empty
#start tracking time
#track temp before or max temps while running
#run code carbon? (in method possibly)
#BFS
#end tracking time
#track after temp

#report findings


# In[10]:


sizes = {4, 5, 6}


with open("results.txt","w") as f:
    f.write("-----EXPERIMENT START-----\n")
    for size in sizes:
        f.write(f"nodes: {size} edges: {size*5}")
        graph = initializeGraph(size,size*5)

        stop_event = threading.Event()
        thread = threading.Thread(target=pullTemp, args=(stop_event,))
        f.write("\n-----DFS-----\n")
        thread.start()
        runMethod(DFS, graph, False)
        stop_event.set()
        thread.join()
        #time.sleep(1)
        #f.write("\n-----DFS Green Optimized-----\n")
        #runMethod(DFS_GREEN, size, True)
        #time.sleep(1)
        #f.write("\n-----BFS-----\n")
        #runMethod(BFS, size, False)
        #time.sleep(1)
        #f.write("\n-----BFS Green Optimized-----\n")
        #runMethod(BFS_GREEN, size, True)


# #Data: grpah: list/array sent to each method
# #DFS: graph, visited array (size of graph), return array/list 
# 
# PROBLEM:
# given a graph (to be outlined)
# search entire 
# 
# keeping comparison of extra memory needed out of actual algorithms (keeping testing to relevancy)
# - subject to change if including memory needed is very impactful for green testing
