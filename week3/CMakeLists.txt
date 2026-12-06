cmake_minimum_required(VERSION 3.16)
project(week3 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
add_compile_options(-Wall -Wextra)

add_library(geometry src/vec2.cpp)
target_include_directories(geometry PUBLIC include)

add_library(gridmap src/gridmap.cpp)
target_include_directories(gridmap PUBLIC include)
target_link_libraries(gridmap PUBLIC geometry)

add_executable(grid_tool apps/main.cpp)
target_link_libraries(grid_tool PRIVATE gridmap)

enable_testing()
add_executable(test_all tests/test_main.cpp)
target_link_libraries(test_all PRIVATE gridmap)
add_test(NAME test_all COMMAND test_all)