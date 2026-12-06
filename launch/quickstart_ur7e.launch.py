from multi_arm_manipulation_aas.constants import *
from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess, 
    RegisterEventHandler, 
    IncludeLaunchDescription
)
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import (
    LaunchConfiguration, 
    FindExecutable
)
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
        "nc", "-vz", IP_UR7E, DASHBOARD_PORT
    ])

    call_power_on = ExecuteProcess(cmd=[
        FindExecutable(name="ros2"), "service", "call", 
        "/dashboard_client/power_on", 
        "std_srvs/srv/Trigger"
    ])

    call_brake_release = ExecuteProcess(cmd=[
        FindExecutable(name="ros2"), "service", "call", 
        "/dashboard_client/brake_release", 
        "std_srvs/srv/Trigger"
    ])
    call_resend = ExecuteProcess(cmd=[
        FindExecutable(name="ros2"), "service", "call", 
        "/io_and_status_controller/resend_robot_program", 
        "std_srvs/srv/Trigger"
    ])

    launch_controller = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            f"{package_dir}/launch/ur_control.launch.py"]),
        launch_arguments={
            "ur_type": "ur7e",
            "robot_ip": IP_UR7E,
            "use_mock_hardware": LaunchConfiguration("use_mock_hardware"),
            "initial_joint_controller": "scaled_joint_trajectory_controller",
            "activate_joint_controller": "true",
            "headless_mode": "true",
            "launch_rviz": "false",
        }.items(),
    )

    launch_moveit = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            f"{package_dir}/launch/ur_moveit.launch.py"]),
        launch_arguments={
            "ur_type": "ur7e",
            "launch_rviz": "true",
        }.items(),
    )


    # launch order

    after__wait_dashboard_server = RegisterEventHandler(
        OnProcessExit(
            target_action=wait_dashboard_server,
            on_exit=[launch_controller, call_power_on]
        )
    )

    after__call_power_on = RegisterEventHandler(
        OnProcessExit(
            target_action=call_power_on,
            on_exit=[call_brake_release]
        )
    )

    after__call_brake_release = RegisterEventHandler(
        OnProcessExit(
            target_action=call_brake_release,
            on_exit=[call_resend]
        )
    )

    after__call_resend = RegisterEventHandler(
        OnProcessExit(
            target_action=call_resend,
            on_exit=[launch_moveit]
        )
    )


    return LaunchDescription(declared_arguments + [
        wait_dashboard_server, 
        after__wait_dashboard_server,
        after__call_power_on,
        after__call_brake_release,
        after__call_resend
    ])
