from collections import defaultdict, deque

# Directed graph
class Graph:

    def __init__(self, vertices: int):
        self.graph = defaultdict(list)
        self.V = vertices
    
    def add_edge(self, u, v):
        self.graph[u].append(v)
    
    # Meant for Directed acyclic graph - can detect a cycle if present
    def topological_sort(self):
        indegree_list = [0]*self.V

        for u in self.graph:
            for v in self.graph[u]:
                indegree_list[v] += 1
        
        dq = deque()
        for node, degree in enumerate(indegree_list):
            if not degree:
                dq.append(node)
        
        topo_order = []
        while(dq):
            node = dq.popleft()
            topo_order.append(node)

            for v in self.graph[node]:
                indegree_list[v] -= 1

                if indegree_list[v] == 0:
                    dq.append(v)
        
        return topo_order


class Solution:

    def findOrder(self, num_courses: int, prerequisites: List[List[int]]) -> List[int]:
        course_graph = Graph(num_courses)

        for a, b in prerequisites:
            course_graph.add_edge(b, a)

        course_order = course_graph.topological_sort()
        # Cyclic nodes can not be processed in topological sort 
        # hence they won't appear in course_order
        return course_order if len(course_order) == num_courses else []
        