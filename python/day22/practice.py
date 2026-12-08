import numpy as np
import matplotlib
matplotlib.use("Agg")            # 画面を出さずに画像ファイルへ保存する設定
import matplotlib.pyplot as plt

#1
x = np.linspace(-3, 3, 100)
y = x*x
plt.plot(x, y, "-")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Quadratic Function")
plt.grid(True)
plt.savefig("parabola.png", dpi=100)
plt.close()

#2
g = np.zeros((5, 5), dtype=int)
g[0, :] = 1
g[-1, :] = 1
g[:, 0] = 1
g[:, -1] = 1
plt.imshow(g, cmap="gray_r")              # 1=黒、0=白
plt.title("Map")
plt.savefig("5map.png", dpi=100)
plt.close()

#3
theta = np.linspace(0, 2*np.pi, 100)
x1 = 2*np.cos(theta)
y1 = 2*np.sin(theta)
plt.plot(x1, y1, "o-")
plt.xlabel("x1")
plt.ylabel("y1")
plt.title("Circle")
plt.grid(True)
plt.axis("equal")
plt.savefig("circle.png", dpi=100)
plt.close()

#4
g = np.zeros((7, 7), dtype=int)
g[0, :] = 1
g[-1, :] = 1
g[:, 0] = 1
g[:, -1] = 1
plt.imshow(g, cmap="gray_r")
xs = [1, 2, 3, 4, 5, 5, 5, 5, 5]
ys = [1, 1, 1, 1, 1, 2 ,3, 4, 5]
plt.plot(xs, ys, "r-o")                   # 経路(赤い線と丸)
plt.scatter([1], [1], c="green", s=200, zorder=3)   # スタート
plt.scatter([5], [5], c="blue",  s=200, zorder=3)   # ゴール
plt.title("Map")
plt.savefig("7map.png", dpi=100)
plt.close()

#5
fig, axes = plt.subplots(1, 2, figsize=(8, 4))
axes[0].plot(x, y)
axes[0].set_title("y=x^2")
axes[1].plot(x1, y1)
axes[1].set_title("Circle")
axes[1].set_aspect("equal")   # 右の図だけ縦横比を揃える
fig.savefig("both2.png", dpi=100)
plt.close(fig)

