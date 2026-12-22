import heapq
nums = [5,2,8,1,3]
heapq.heapify(nums)
print(heapq.heappop(nums))
print(nums)# min heap

import heapq
heap = []
heapq.heappush(heap,30)
heapq.heappush(heap,10)
heapq.heappush(heap,20)
print(heapq.heappop(heap))

#max heap
import heapq
nums = [5,2,8,1]
heap = [-num for num in nums]
heapq.heapify(heap)
print(-heapq.heappop(heap))

#top k frequent elements
from collections import Counter
nums = [1,1,1,2,2,3]
freq = Counter(nums)
result = sorted(
    freq,
    key=freq.get,
    reverse = True
)
print(result[:2])