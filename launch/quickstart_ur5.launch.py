from multi_arm_manipulation_aas.constants import *
from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess, 
    RegisterEventHandler, 
    IncludeLaunchDescription,
)
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
import os.path



def generate_launch_description():
    package_dir = os.path.join("src", PACKAGE_NAME)

    # arguments

    declared_arguments = [
        DeclareLaunchArgument(
            "use_mock_hardware",
            default_value="false",
            description="Start robot with mock hardware mirroring command to its states.",    
        )
    ]


    # launch actions

    wait_dashboard_server = ExecuteProcess(cmd=[
        "nc", "-vz", IP_UR5, DASHBOARD_PORT
    ])

    build_ext_control_helper1 = ExecuteProcess(cmd=[
        "mkdir", f"{package_dir}/helpers/build"
    ])
    build_ext_control_helper2 = ExecuteProcess(cmd=[
        "cmake", "-S", f"{package_dir}/helpers", "-B", f"{package_dir}/helpers/build"
    ])
    build_ext_control_helper3 = ExecuteProcess(cmd=[
        "cmake", "--build", f"{package_dir}/helpers/build"
    ])

    exec_ext_control_helper = ExecuteProcess(cmd=[
        f"{package_dir}/helpers/build/launch_ec", IP_UR5, "/programs/remote_control.urp"
    ])

    launch_controller = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            "src/multi_arm_manipulation_aas/launch/ur_control.launch.py"]),
        launch_arguments={
            "ur_type": "ur5",
            "robot_ip": IP_UR5,
            "use_mock_hardware": LaunchConfiguration("use_mock_hardware"),
            "initial_joint_controller": "scaled_joint_trajectory_controller",
            "activate_joint_controller": "true",
            "headless_mode": "false",
            "launch_rviz": "false",
        }.items(),
    )

    launch_moveit = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            "src/multi_arm_manipulation_aas/launch/ur_moveit.launch.py"]),
        launch_arguments={
            "ur_type": "ur5",
            "launch_rviz": "true",
        }.items(),
    )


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

    after__build_ext_control_helper3 = RegisterEventHandler(
        OnProcessExit(
            target_action=build_ext_control_helper3,
            on_exit=[wait_dashboard_server]
        )
    )

    after__wait_dashboard_server = RegisterEventHandler(
        OnProcessExit(
            target_action=wait_dashboard_server,
            on_exit=[launch_controller, exec_ext_control_helper]
        )
    )

    after__exec_ext_control_helper = RegisterEventHandler(
        OnProcessExit(
            target_action=exec_ext_control_helper,
            on_exit=[launch_moveit]
        )
    )


    return LaunchDescription(declared_arguments + [
        build_ext_control_helper1,
        after__build_ext_control_helper1,
        after__build_ext_control_helper2,
        after__build_ext_control_helper3,
        after__wait_dashboard_server,
        after__exec_ext_control_helper
    ])
