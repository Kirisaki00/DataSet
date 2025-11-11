import heapq

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

heuristic = {
    'A': 10,
    'B': 6,
    'C': 4,
    'D': 7,
    'E': 3,
    'F': 0
}

def best_first_search(start, goal):
    visited = set()
    priority_queue = []
    heapq.heappush(priority_queue, (heuristic[start], start))

    while priority_queue:
        h, node = heapq.heappop(priority_queue)
        print(node, end=" ")

        if node == goal:
            print("\nGoal Reached")
            return

        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                heapq.heappush(priority_queue, (heuristic[neighbor], neighbor))

start_node = 'A'
goal_node = 'F'
best_first_search(start_node, goal_node)
