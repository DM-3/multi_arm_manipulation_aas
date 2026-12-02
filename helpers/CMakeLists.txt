cmake_minimum_required(VERSION 3.11.0) # That's the minimum required version for FetchContent
project(launch_ec)

find_package(ur_client_library REQUIRED)

add_executable(launch_ec launch_UR_Caps_Ext_Control.cpp)
target_link_libraries(launch_ec ur_client_library::urcl)

