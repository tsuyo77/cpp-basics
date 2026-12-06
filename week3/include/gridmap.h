#pragma once

#include <iosfwd>
#include <string>
#include <vector>

#include "grid2d.h"
#include "vec2.h"

struct Cell {
    int x;
    int y;
};

// CSV(0=空き、1=障害物)を読む。不正なら std::runtime_error
Grid2D<int> parse_grid(std::istream& in);
Grid2D<int> load_grid(const std::string& path);
void save_grid(const std::string& path, const Grid2D<int>& g);

int count_obstacles(const Grid2D<int>& g);

// 4方向のうち、範囲内で障害物でないマス
std::vector<Cell> free_neighbors(const Grid2D<int>& g, int x, int y);

// マスの中心のワールド座標: ((x+0.5)*resolution, (y+0.5)*resolution)
Vec2 cell_to_world(int x, int y, double resolution);