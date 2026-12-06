# list
v = [10, 20, 30]
v.append(40)               # push_back
print(v, len(v))           # [10, 20, 30, 40] 4
print(v[0], v[-1])         # 10 40(-1 は最後の要素)
print(v[1:3])              # [20, 30](スライス。3番目は含まない)
for x in v:
    print(x)

# tuple(座標のペアに使う)
p = (3, 4)
x, y = p                   # 展開して受け取る
print(x, y)

# dict
d = {"apple": 3, "banana": 5}
d["cherry"] = 7
print(d["apple"])
print("banana" in d)       # True(キーがあるか)
for k, val in d.items():
    print(k, val)

# set
s = {1, 2, 3}
s.add(2)                   # 重複は入らない
s.add(4)
print(s, 3 in s)           # {1, 2, 3, 4} True

# 座標を set / dict のキーにする(BFSの訪問済み管理)
visited = set()
visited.add((0, 0))
print((0, 0) in visited)   # True
print((1, 0) in visited)   # False

parent = {(0, 0): None}
parent[(1, 0)] = (0, 0)
print(parent)