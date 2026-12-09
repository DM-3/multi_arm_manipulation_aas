# Multi Arm Manipulation
Exploring manipulation of objects through cooperative simultanious movement of multiple robot manipulators.

Project for course "Development of Automatic and Autonomous Systems".

The following two robots are used in this project:
- UR7e: ```192.168.0.1```
- UR5: ```192.168.0.2```


## Setup
**Set static IP4 address:** \
navigate to settings -> network -> configure wired \
set static ip4 to ```192.168.0.100```

**Install ROS Jazzy and UR utilities:**
```sh
sudo apt install ros-jazzy-ur
```

**Create ROS workspace, clone repository, build:**
```sh
mkdir -p ws_aas/src \
  && cd ws_aas/src \
  && git clone https://github.com/DM-3/multi_arm_manipulation_aas.git \
  && cd ../.. \
  && colcon build
```

**Quickstart UR5:**
```sh
source install/local_setup.bash \
&& ros2 launch multi_arm_manipulation_aas quickstart_ur5.launch.py
```

**Quickstart UR7e:**
```sh
source install/local_setup.bash \
&& ros2 launch multi_arm_manipulation_aas quickstart_ur7e.launch.py
```

## Individual Commands for working with UR5 and UR7e
- see: [UR ROS2 Driver launch files](https://github.com/UniversalRobots/Universal_Robots_ROS2_Driver/tree/jazzy)


### Read and Save Calibration Data
- see: [documentation usage](https://docs.universal-robots.com/Universal_Robots_ROS_Documentation/jazzy/doc/ur_robot_driver/ur_calibration/doc/usage.html)

**UR5**:
```sh
ros2 launch ur_calibration calibration_correction.launch.py \
  robot_ip:=192.168.0.2 \
  target_filename:="${HOME}/ur5_calibration.yaml"
```

**UR7e**:
```sh
ros2 launch ur_calibration calibration_correction.launch.py \
  robot_ip:=192.168.0.1 \
  target_filename:="${HOME}/ur7e_calibration.yaml"
```


### Start Driver and Connect to Robot
- see: [documentation startup](https://docs.universal-robots.com/Universal_Robots_ROS_Documentation/jazzy/doc/ur_robot_driver/ur_robot_driver/doc/usage/startup.html)

**UR5**:
```sh
ros2 launch ur_robot_driver ur_control.launch.py \
  ur_type:=ur5 \
  robot_ip:=192.168.0.2 \
  kinematics_params_file:="${HOME}/ur5_calibration.yaml" \
  use_mock_hardware:=false \
  initial_joint_controller:=scaled_joint_trajectory_controller \
  headless_mode:=false \
  launch_rviz:=false
```

**UR7e**:
```sh
ros2 launch ur_robot_driver ur_control.launch.py \
  ur_type:=ur7e \
  robot_ip:=192.168.0.1 \
  kinematics_params_file:="${HOME}/ur7e_calibration.yaml" \
  use_mock_hardware:=false \
  initial_joint_controller:=scaled_joint_trajectory_controller \
  headless_mode:=true \
  launch_rviz:=false
```


### Initialize Robot
**UR5** (teach panel)
- initialize robot -> turn on -> start
- run program -> load program -> "remote_control.urp" -> 

**UR7e**
- teach panel: switch to remote control (near top right corner)
```sh
ros2 service call /dashboard_client/power_on std_srvs/srv/Trigger && \
ros2 service call /dashboard_client/brake_release std_srvs/srv/Trigger
```


### Read Safety Mode
```sh
ros2 topic echo /io_and_status_controller/safety_mode \
  ur_dashboard_msgs/msg/SafetyMode \
  --qos-reliability reliable \
  --qos-durability transient_local \
  --qos-depth 1 \
  --once
```


### Launch MoveIt and RViz
**UR5**:
```sh
ros2 launch ur_moveit_config ur_moveit.launch.py \
  ur_type:=ur5 \
  launch_rviz:=true
```
- plan and execute trajectories

**UR7e**:
```sh
ros2 launch ur_moveit_config ur_moveit.launch.py \
  ur_type:=ur7e \
  launch_rviz:=true
```
- plan and execute trajectories 
- after executing for the first time, call: ```ros2 service call /io_and_status_controller/resend_robot_program std_srvs/srv/Trigger```

## Raspi5 Camera
- A_A_S#2026 ip: 192.168.189.8 (Is not fix yet)
- local Net ip:  192.168.0.3

username: pi
