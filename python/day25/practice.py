import heapq
#1
h = []
heapq.heappush(h,9)
heapq.heappush(h,4)
heapq.heappush(h,7)
heapq.heappush(h,1)
heapq.heappush(h,8)

while h:
    h1 = heapq.heappop(h)
    print("h=",h1)
#2
h2 = []
heapq.heappush(h2,(9,(1,3)))
heapq.heappush(h2,(4,(1,3)))
heapq.heappush(h2,(4,(1,2)))
heapq.heappush(h2,(4,(2,1)))

while h2:
    h3 = heapq.heappop(h2)
    print("h2=",h3)

#3
def manhattan(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

start = (1, 1)
goal = (5, 4)
print(manhattan(start, goal))

#4
goal = (4, 3)
width, height = 5, 4
for y in range(height):
    print([manhattan((x, y), goal) for x in range(width)])

#5
#h は、壁を無視した見積もりです。ゴールが壁で囲まれていても、ゴールの近くのマスは h が小さいので、有望に見えます。
#A* は、有望そうなマスから探すので、ゴールの周りの行き止まりを、延々と調べます。
#最終的に到達できないと分かるのは、到達できる全マスを調べ終えたときです。結局 BFS と同じだけ探索することになり、A* の利点がなくなります。