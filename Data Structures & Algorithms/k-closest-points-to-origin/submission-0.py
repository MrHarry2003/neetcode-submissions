from heapq import heapify, heappush, heappop

class PointFromOrigin:
    # Assumes that the point is a list of len 2 having [x1, y1] 2D coordinates
    def __init__(self, point: List[int, int], distance_from_origin: int):
        self.point = point
        self.distance_from_orign = distance_from_origin

    # Enables obj1 > obj2 comparisons based on their distance property.
    def __lt__(self, other):
        return self.distance_from_orign < other.distance_from_orign

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        heapify(heap)

        for point in points:
            # Storing the negative of distance to make it work like max-heap
            euc_distance = -self.euclidean_distance_from_origin(point[0], point[1])
            point_dist_obj = PointFromOrigin(point, euc_distance)
            heappush(heap, point_dist_obj)
            if len(heap) > k: heappop(heap)
        
        return [point.point for point in heap]
        
    # The origin point(x2, y2) becomes (0, 0) when calculating distance from origin
    def euclidean_distance_from_origin(self, x1:int, y1: int) -> int:
        distance_from_origin = (x1**2 + y1**2)**(1/2)
        return distance_from_origin