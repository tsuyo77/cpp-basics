#include <iostream>
#include "grid2d.h"
#include "vec2.h"
#include "gridmap.h"

int main(int argc, char* argv[]) {
    if (argc < 2) {
        std::cerr << "使い方: " << argv[0] << " <csvファイル>\n";
        return 1;
    }

    try {
        Grid2D<int> g = load_grid(argv[1]);

        std::cout << "サイズ: " << g.width() << " x " << g.height() << "\n";
        std::cout << "障害物の数: " << count_obstacles(g) << "\n";
        std::cout << "(0,0) の移動可能な隣接セル数: "
                  << free_neighbors(g, 0, 0).size() << "\n";

        Vec2 w = cell_to_world(1, 2, 0.5);
        std::cout << "セル(1,2) のワールド座標: " << w << "\n";   // operator<< が無ければ w.x, w.y

        // 外周を壁(1)にした地図を作って保存
        Grid2D<int> wall(g.width(), g.height(), 0);
        for (int y = 0; y < wall.height(); y++)
            for (int x = 0; x < wall.width(); x++)
                    wall.at(x, y) = 1;
        save_grid("out.csv", wall);
        std::cout << "out.csv に保存しました\n";
    } catch (const std::exception& e) {
        std::cerr << "エラー: " << e.what() << "\n";
        return 1;
    }
    return 0;
}


