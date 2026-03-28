from collections import deque

queue = deque()

queue.append("A")
queue.append("B")
queue.append("C")

print("현재 큐:", list(queue))

first = queue.popleft()
print("꺼낸 데이터:", first)

print("현재 큐:", list(queue))