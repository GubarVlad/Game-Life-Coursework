cmake_minimum_required(VERSION 3.16)
project(GameOfLife CXX)
set(CMAKE_CXX_STANDARD 17)
if(MSVC)
    add_compile_options(/utf-8)
endif()

include(FetchContent)
set(BUILD_SHARED_LIBS OFF)
FetchContent_Declare(SFML
        GIT_REPOSITORY https://github.com/SFML/SFML.git
        GIT_TAG 2.6.1)
FetchContent_MakeAvailable(SFML)

add_executable(GameOfLife main.cpp)
target_link_libraries(GameOfLife PRIVATE sfml-graphics)