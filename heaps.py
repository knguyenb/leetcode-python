import heapq
nums = [10,20,15,30,40]

#convert into a max-heap by inverting values
max_heap = [-n for n in nums]
heapq.heapify(max_heap)

#access largest element
print("Largest element:", -max_heap[0])

#we store negative values so that the smallest (negative largest) is treated as root

h = [1,2,3,4,5,6]
heapq.heapify(h)
heapq.heappush(h,5)
print(h)

#pop the smallest elemnent from the heap
min = heapq.heappop(h)
print("Smallest: ", min)
print(h)
min = heapq.heappushpop(h,0)
print(min)
print(h) #first pushes 0 into the heap and immediately pops the smallest element (which is also 5)

maxi = heapq.nlargest(3,h)
print("3 largest elements: ", maxi)

min = heapq.nsmallest(3,h)
print("3 smallest elements: ", min)

#heapreplace() removes the smallest element and inverts a new one in a single step, returning the removed value
#heapq.merge() combines multiple sorted iterables into a single sorted sequence

h1 = [10,20,15,30,40]
heapq.heapify(h1)

min = heapq.heapreplace(h1, 5)
print(min)
print(h1)

h2 = [2,3,6,8]
h3 = list(heapq.merge(sorted(h1), sorted(h2)))
print("Merged heap: ", h3)
