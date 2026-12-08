import numpy as np
import matplotlib
matplotlib.use("Agg")            # 画面を出さずに画像ファイルへ保存する設定
import matplotlib.pyplot as plt

# 1. 折れ線
x = np.linspace(0, 2 * np.pi, 100)       # 0〜2π を100点に分割
plt.plot(x, np.sin(x), label="sin")
plt.plot(x, np.cos(x), label="cos")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()                              # 凡例
plt.grid(True)
plt.savefig("sincos.png", dpi=100)
plt.close()                               # 次の図に前の図が混ざらないよう閉じる

# 2. 地図に経路を重ねる
g = np.zeros((5, 5), dtype=int)
g[0, :] = 1
g[-1, :] = 1
g[:, 0] = 1
g[:, -1] = 1
g[2, 1:3] = 1                             # 内側の障害物(y=2, x=1〜2)

plt.imshow(g, cmap="gray_r")              # 1=黒、0=白
xs = [1, 2, 3, 3, 3]
ys = [1, 1, 1, 2, 3]
plt.plot(xs, ys, "r-o")                   # 経路(赤い線と丸)
plt.scatter([1], [1], c="green", s=200, zorder=3)   # スタート
plt.scatter([3], [3], c="blue",  s=200, zorder=3)   # ゴール
plt.title("map with path")
plt.savefig("map.png", dpi=100)
plt.close()

# 3. 2つの図を横に並べる
fig, axes = plt.subplots(1, 2, figsize=(8, 4))
axes[0].plot(x, np.sin(x))
axes[0].set_title("sin")
axes[1].imshow(g, cmap="gray_r")
axes[1].set_title("map")
fig.savefig("both.png", dpi=100)
plt.close(fig)