import sys
from collections import deque

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def load_csv(path):
    grid = np.loadtxt(path, delimiter=",", dtype=int, ndmin=2)
    return grid


def bfs(grid, start, goal):
    """(x, y) で受け取り、最短経路の list を返す。なければ None"""
    h, w = grid.shape
    for name, (x, y) in (("スタート", start), ("ゴール", goal)):
        if not (0 <= x < w and 0 <= y < h):
            raise ValueError(f"{name} {(x, y)} が地図の外です")
        if grid[y, x] != 0:
            raise ValueError(f"{name} {(x, y)} が障害物の上です")

    parent = {start: None}
    q = deque([start])
    while q:
        x, y = q.popleft()
        if (x, y) == goal:
            break
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and grid[ny, nx] == 0 and (nx, ny) not in parent:
                parent[(nx, ny)] = (x, y)
                q.append((nx, ny))

    if goal not in parent:
        return None
    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return path[::-1]


def draw(grid, start, goal, path, out_png):
    plt.imshow(grid, cmap="gray_r")
    if path:
        plt.plot([p[0] for p in path], [p[1] for p in path], "r-o")
        plt.title(f"BFS shortest path ({len(path) - 1} steps)")
    else:
        plt.title("no path")
    plt.scatter([start[0]], [start[1]], c="green", s=200, zorder=3)
    plt.scatter([goal[0]], [goal[1]], c="blue", s=200, zorder=3)
    plt.savefig(out_png, dpi=100)
    plt.close()


def main():
    if len(sys.argv) != 2:
        print("使い方: python plan_path.py <csv>")
        return 1
    try:
        grid = load_csv(sys.argv[1])
        h, w = grid.shape
        start, goal = (0, 0), (w - 1, h - 1)
        path = bfs(grid, start, goal)
    except (OSError, ValueError) as e:
        print("エラー:", e)
        return 1

    if path is None:
        print("経路がありません")
    else:
        print(f"経路あり: {len(path) - 1} ステップ")
        print(path)
    draw(grid, start, goal, path, "path.png")
    print("path.png に保存しました")
    return 0


sys.exit(main())