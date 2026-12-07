from multi_arm_manipulation_aas.constants import *
from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess, 
    RegisterEventHandler, 
    IncludeLaunchDescription,
    GroupAction
)
from launch_ros.actions import PushROSNamespace
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
import os.path



def generate_launch_description():
    package_dir = os.path.join("src", PACKAGE_NAME)
    namespace = "/r2"

    # arguments

    declared_arguments = [
        DeclareLaunchArgument(
            "use_mock_hardware",
            default_value="false",
            description="Start robot with mock hardware mirroring command to its states.",    
        )
    ]


    # launch actions

    launch_controller_t = IncludeLaunchDescription(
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
            "controllers_file": f"{package_dir}/config/r2_controllers.yaml",
            "namespace": namespace
        }.items(),
    )
    launch_controller = GroupAction(actions=[
        PushROSNamespace(namespace),
        launch_controller_t
    ])

    return LaunchDescription(declared_arguments + [launch_controller])
