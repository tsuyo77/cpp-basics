#include "gridmap.h"

#include <array>
#include <fstream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {

// 文字列を int に変換する。失敗したら「何行何列か」を付けて例外にする
int parse_cell(const std::string& s, int row, int col) {
    try {
        std::size_t pos = 0;
        int v = std::stoi(s, &pos);
        if (pos != s.size()) {
            throw std::invalid_argument("trailing");   // "1a" のようなものを弾く
        }
        return v;
    } catch (const std::logic_error&) {                // invalid_argument と out_of_range
        throw std::runtime_error("行" + std::to_string(row + 1) +
                                 " 列" + std::to_string(col + 1) +
                                 " に数値でない値があります: '" + s + "'");
    }
}

}  // namespace

Grid2D<int> parse_grid(std::istream& in) {
    std::vector<std::vector<int>> rows;
    std::string line;

    while (std::getline(in, line)) {
        if (line.empty()) continue;                    // 空行は無視

        int row = static_cast<int>(rows.size());
        std::vector<int> r;
        std::stringstream ss(line);
        std::string item;
        int col = 0;
        while (std::getline(ss, item, ',')) {
            r.push_back(parse_cell(item, row, col));
            col++;
        }

        if (!rows.empty() && r.size() != rows[0].size()) {
            throw std::runtime_error("行" + std::to_string(row + 1) +
                                     " の列数が他の行と違います");
        }
        rows.push_back(r);
    }

    if (rows.empty()) {                                // rows[0] を触る前に必ずチェック
        throw std::runtime_error("データが空です");
    }

    int height = static_cast<int>(rows.size());
    int width  = static_cast<int>(rows[0].size());
    Grid2D<int> g(width, height, 0);
    for (int y = 0; y < height; y++)
        for (int x = 0; x < width; x++)
            g.at(x, y) = rows[y][x];
    return g;
}

Grid2D<int> load_grid(const std::string& path) {
    std::ifstream in(path);
    if (!in) {
        throw std::runtime_error("ファイルを開けません: " + path);
    }
    return parse_grid(in);
}

void save_grid(const std::string& path, const Grid2D<int>& g) {
    std::ofstream out(path);
    if (!out) {
        throw std::runtime_error("ファイルを開けません: " + path);
    }
    for (int y = 0; y < g.height(); y++) {
        for (int x = 0; x < g.width(); x++) {
            if (x > 0) out << ',';
            out << g.at(x, y);
        }
        out << '\n';
    }
}

int count_obstacles(const Grid2D<int>& g) {
    int n = 0;
    for (int y = 0; y < g.height(); y++)
        for (int x = 0; x < g.width(); x++)
            if (g.at(x, y) == 1) n++;
    return n;
}

std::vector<Cell> free_neighbors(const Grid2D<int>& g, int x, int y) {
    const std::array<int, 4> dx = {1, -1, 0, 0};
    const std::array<int, 4> dy = {0, 0, 1, -1};

    std::vector<Cell> result;
    for (int i = 0; i < 4; i++) {
        int nx = x + dx[i];
        int ny = y + dy[i];
        if (g.in_bounds(nx, ny) && g.at(nx, ny) == 0) {   // 範囲チェックを先にする
            result.push_back(Cell{nx, ny});
        }
    }
    return result;
}

Vec2 cell_to_world(int x, int y, double resolution) {
    return Vec2((x + 0.5) * resolution, (y + 0.5) * resolution);   // セルの中心
}