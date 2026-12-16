from multi_arm_manipulation_aas.constants import *
from launch import LaunchDescription
from launch.actions import (
    ExecuteProcess,
    RegisterEventHandler
)
from launch.event_handlers import OnProcessExit
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare



def generate_launch_description():

    # launch actions

    build_ext_control_helper1 = ExecuteProcess(cmd=[
        "mkdir", 
        "-p",
        PathJoinSubstitution(
            [FindPackageShare(PACKAGE_NAME), "helpers", "build"]
        )
    ])
    build_ext_control_helper2 = ExecuteProcess(cmd=[
        "cmake", 
        "-S", 
        PathJoinSubstitution(
            [FindPackageShare(PACKAGE_NAME), "helpers"]
        ),
        "-B", 
        PathJoinSubstitution(
            [FindPackageShare(PACKAGE_NAME), "helpers", "build"]
        )
    ])
    build_ext_control_helper3 = ExecuteProcess(cmd=[
        "cmake", 
        "--build", 
        PathJoinSubstitution(
            [FindPackageShare(PACKAGE_NAME), "helpers", "build"]
        )
    ])


    # launch order

    after__build_ext_control_helper1 = RegisterEventHandler(
        OnProcessExit(
            target_action=build_ext_control_helper1,
            on_exit=[build_ext_control_helper2]
        )
    )

    after__build_ext_control_helper2 = RegisterEventHandler(
        OnProcessExit(
            target_action=build_ext_control_helper2,
            on_exit=[build_ext_control_helper3]
        )
    )

    return LaunchDescription([build_ext_control_helper1,
                              after__build_ext_control_helper1,
                              after__build_ext_control_helper2])
