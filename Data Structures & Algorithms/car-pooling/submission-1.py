class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        #O(N) solution possible if we take into account range of start and end
        
        points = []
        for passengers, start, end in trips:
            points.append([start, passengers])
            points.append([end, -passengers])

        points.sort()
        curPass = 0
        for point, passengers in points:
            curPass += passengers
            if curPass > capacity:
                return False

        return True
        