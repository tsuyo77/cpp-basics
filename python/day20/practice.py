#1
nums = [3, 1, 4, 1, 5, 9, 2, 6]
even_list = []

even_list = [i for i in nums if i % 2 == 0]

print(f"偶数のリストは{even_list}")

#2
unique = set(nums)
print(len(unique))

#3
text = "hello world"
count = {}

for c in text:
    count[c] = count.get(c, 0) + 1

print(count)

#4
p = (0, 0)
x, y = p                                       # p を x=0, y=0 に分解する
dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]      # 右・左・上・下の移動量

neighbors = []
for dx, dy in dirs:                            # 4方向を1つずつ取り出して
    neighbors.append((x + dx, y + dy))         # 今の (x, y) に足した座標をリストへ追加

print(neighbors)                               # [(1, 0), (-1, 0), (0, 1), (0, -1)]



#5 
score = {"A": 80, "B": 65, "C": 92}
best = max(score, key=score.get)
print(f"最高点は{best}: {score[best]}")