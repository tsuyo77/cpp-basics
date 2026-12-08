from collections import deque

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.animation import FuncAnimation, PillowWriter


def bfs_trace(grid, start, goal):
    """発見した順 order と、最短経路 path を返す"""
    h, w = grid.shape
    parent = {start: None}
    order = [start]
    q = deque([start])
    while q:
        x, y = q.popleft()
        if (x, y) == goal:
            break
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and grid[ny, nx] == 0 and (nx, ny) not in parent:
                parent[(nx, ny)] = (x, y)
                order.append((nx, ny))
                q.append((nx, ny))

    path = []
    if goal in parent:
        cur = goal
        while cur is not None:
            path.append(cur)
            cur = parent[cur]
        path.reverse()
    return order, path


grid = np.zeros((10, 10), dtype=int)
grid[0, :] = 1
grid[-1, :] = 1
grid[:, 0] = 1
grid[:, -1] = 1
grid[3, 1:7] = 1
grid[6, 3:9] = 1
start, goal = (1, 1), (8, 8)

order, path = bfs_trace(grid, start, goal)
print(f"探索したセル数: {len(order)}, 経路のステップ数: {max(len(path) - 1, 0)}")

# 表示用の色番号: 0=空き 1=壁 2=探索済み 3=経路 4=スタート 5=ゴール
cmap = ListedColormap(["white", "black", "lightskyblue", "red", "green", "blue"])


def make_frame(i):
    disp = grid.copy()
    for (x, y) in order[:i + 1]:
        disp[y, x] = 2
    if i + 1 > len(order):
        for (x, y) in path[:i + 1 - len(order)]:
            disp[y, x] = 3
    disp[start[1], start[0]] = 4
    disp[goal[1], goal[0]] = 5
    return disp


fig, ax = plt.subplots(figsize=(5, 5))
im = ax.imshow(make_frame(0), cmap=cmap, vmin=0, vmax=5, interpolation="nearest")
ax.set_xticks([])
ax.set_yticks([])


def update(i):
    im.set_data(make_frame(i))
    ax.set_title(f"BFS step {min(i + 1, len(order))}")
    return [im]


n_frames = len(order) + len(path) + 10      # 最後の10フレームは完成図で一時停止
anim = FuncAnimation(fig, update, frames=n_frames, blit=False)
anim.save("bfs.gif", writer=PillowWriter(fps=10))
print("bfs.gif に保存しました")