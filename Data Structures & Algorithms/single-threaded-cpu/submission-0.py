class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:

        task = []
        res = []
        for i in range(0,len(tasks)):
            task.append([tasks[i][0],tasks[i][1],i])
        
        task.sort()

        minHeap = []
        i,time = 0, task[0][0]

        while minHeap or i < len(task):
            while i < len(task) and time >= task[i][0]:
                heapq.heappush(minHeap,[task[i][1],task[i][2]])
                i+=1
            
            if not minHeap:
                time = task[i][0]
            else:
                tt,index = heapq.heappop(minHeap)
                time += tt
                res.append(index)

        return res
        