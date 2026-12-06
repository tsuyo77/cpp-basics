#include <cmath>
#include <cstdio>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>

#include "grid2d.h"
#include "gridmap.h"
#include "vec2.h"

static int failures = 0;

void check(const char* name, bool ok) {
    std::cout << (ok ? "[PASS] " : "[FAIL] ") << name << "\n";
    if (!ok) failures++;
}

template <typename F>
bool throws_runtime(F f) {
    try {
        f();
    } catch (const std::runtime_error&) {
        return true;
    } catch (...) {
        return false;
    }
    return false;
}

bool near(double a, double b) { return std::abs(a - b) < 1e-9; }

int main() {
    Grid2D<char> gc(4, 3, '.');
    gc.at(3, 2) = '#';
    check("Grid2D size", gc.width() == 4 && gc.height() == 3);
    check("Grid2D at", gc.at(3, 2) == '#' && gc.at(0, 0) == '.');
    check("in_bounds",
          gc.in_bounds(3, 2) && !gc.in_bounds(4, 0) && !gc.in_bounds(0, -1));

    std::istringstream ss("0,0,1\n0,1,0\n");
    Grid2D<int> g = parse_grid(ss);
    check("parse size", g.width() == 3 && g.height() == 2);
    check("parse values", g.at(2, 0) == 1 && g.at(1, 1) == 1 && g.at(0, 0) == 0);
    check("count_obstacles", count_obstacles(g) == 2);

    check("neighbors (0,0)", free_neighbors(g, 0, 0).size() == 2);
    auto n = free_neighbors(g, 1, 0);
    check("neighbors (1,0)", n.size() == 1 && n[0].x == 0 && n[0].y == 0);

    Vec2 w = cell_to_world(1, 2, 0.5);
    check("cell_to_world", near(w.x(), 0.75) && near(w.y(), 1.25));

    check("bad cell throws", throws_runtime([] {
        std::istringstream s("0,x\n");
        parse_grid(s);
    }));
    check("uneven rows throws", throws_runtime([] {
        std::istringstream s("0,0,1\n0,0\n");
        parse_grid(s);
    }));
    check("empty throws", throws_runtime([] {
        std::istringstream s("");
        parse_grid(s);
    }));
    check("missing file throws",
          throws_runtime([] { load_grid("no_such_file.csv"); }));
    check("save bad path throws",
          throws_runtime([&] { save_grid("no_such_dir/x.csv", g); }));

    save_grid("roundtrip_test.csv", g);
    Grid2D<int> r = load_grid("roundtrip_test.csv");
    bool same = (r.width() == g.width() && r.height() == g.height());
    for (int y = 0; same && y < g.height(); y++) {
        for (int x = 0; x < g.width(); x++) {
            if (r.at(x, y) != g.at(x, y)) same = false;
        }
    }
    check("save/load roundtrip", same);
    std::remove("roundtrip_test.csv");

    return failures == 0 ? 0 : 1;
}