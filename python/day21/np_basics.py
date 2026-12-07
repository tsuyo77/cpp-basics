import numpy as np

# 配列と演算(要素ごとに計算される)
a = np.array([1, 2, 3])
b = np.array([10, 20, 30])
print(a + b)             # [11 22 33]
print(a * 2)             # [2 4 6]

# 2次元配列
m = np.array([[1, 2, 3],
              [4, 5, 6]])
print(m.shape)           # (2, 3)  ← (行数, 列数)
print(m[1, 2])           # 6       ← m[行, 列]
print(m[:, 0])           # [1 4]   ← 0列目すべて
print(m.T.shape)         # (3, 2)  ← 転置
print(m.sum())           # 21
print(m.sum(axis=0))     # [5 7 9] ← 列ごとの合計
print(m.sum(axis=1))     # [ 6 15] ← 行ごとの合計

# ブロードキャスト(形が違っても自動で広げて計算)
print(m + np.array([10, 20, 30]))
# [[11 22 33]
#  [14 25 36]]

# 地図として使う(注意: 添字は g[y, x] の順)
g = np.zeros((4, 5), dtype=int)   # 4行5列、すべて0
g[0, 3] = 1                        # y=0, x=3 を障害物に
g[1:3, 1] = 1                      # y=1〜2, x=1 を障害物に
print(g)
print((g == 1).sum())              # 障害物の数 → 3

# 回転行列(90度回転)
theta = np.pi / 2
R = np.array([[np.cos(theta), -np.sin(theta)],
              [np.sin(theta),  np.cos(theta)]])
p = np.array([1, 0])
print(np.round(R @ p, 3))          # [0. 1.]