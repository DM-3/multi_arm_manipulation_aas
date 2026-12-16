from multi_arm_manipulation_aas.constants import *
from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess, 
    RegisterEventHandler, 
    IncludeLaunchDescription,
    GroupAction
)
from launch.conditions import (
    IfCondition, 
    UnlessCondition
)
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import (
    LaunchConfiguration, 
    FindExecutable,
    PathJoinSubstitution
)
from launch_ros.actions import PushROSNamespace
from launch_ros.substitutions import FindPackageShare



def generate_launch_description():
    robot = R1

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
        "nc", "-vz", robot.ip, DASHBOARD_PORT
    ])

    call_power_on = ExecuteProcess(cmd=[
        FindExecutable(name="ros2"), "service", "call", 
        f"{robot.namespace}/dashboard_client/power_on", 
        "std_srvs/srv/Trigger"
    ])

    call_brake_release = ExecuteProcess(cmd=[
        FindExecutable(name="ros2"), "service", "call", 
        f"{robot.namespace}/dashboard_client/brake_release", 
        "std_srvs/srv/Trigger"
    ])
    call_resend = ExecuteProcess(cmd=[
        FindExecutable(name="ros2"), "service", "call", 
        f"{robot.namespace}/io_and_status_controller/resend_robot_program", 
        "std_srvs/srv/Trigger"
    ])

    launch_controller = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution(
                [FindPackageShare(PACKAGE_NAME), "launch", "ur_control.launch.py"]
            )
        ),
        launch_arguments={
            "ur_type": robot.type,
            "robot_ip": robot.ip,
            "use_mock_hardware": LaunchConfiguration("use_mock_hardware"),
            "initial_joint_controller": "scaled_joint_trajectory_controller",
            "activate_joint_controller": "true",
            "headless_mode": "true",
            "launch_rviz": "false",
            "controllers_file": PathJoinSubstitution([FindPackageShare(PACKAGE_NAME), 
                                "config", f"{robot.namespace[1:]}_controllers.yaml"]),
            "namespace": robot.namespace,
            "reverse_port": "50101",
            "script_sender_port": "50102",
            "trajectory_port": "50103",
            "script_command_port": "50104"
        }.items(),
    )

    launch_moveit = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution(
                [FindPackageShare(PACKAGE_NAME), "launch", "ur_moveit.launch.py"]
            )
        ),
        launch_arguments={
            "ur_type": robot.type,
            "launch_rviz": "true",
            "rviz_config_file": PathJoinSubstitution([FindPackageShare(PACKAGE_NAME),
                                "config", f"{robot.namespace[1:]}_moveit.rviz"]),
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


    # distinguish real vs mock hardware launch

    real_group = GroupAction(
        condition=UnlessCondition(LaunchConfiguration("use_mock_hardware")),
        actions=[
            PushROSNamespace(robot.namespace),
            after__wait_dashboard_server,
            after__call_power_on,
            after__call_brake_release,
            after__call_resend,
            wait_dashboard_server, 
        ],
        scoped=False
    )

    mock_group = GroupAction(
        condition=IfCondition(LaunchConfiguration("use_mock_hardware")),
        actions=[
            PushROSNamespace(robot.namespace),
            launch_controller,
            launch_moveit
        ],
        scoped=False
    )

    return LaunchDescription(declared_arguments + [real_group, mock_group])
