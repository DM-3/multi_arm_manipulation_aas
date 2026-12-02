# Automatic_and_Autonomous_Systems
**Quickstart UR5:**
```sh
chmod +x quickstart_ur5.sh && ./quickstart_ur5.sh
```
**Quickstart UR7e:**
```sh
chmod +x quickstart_ur7e.sh && ./quickstart_ur7e.sh
```


# Commands for working with UR5 and UR7e
- see: [UR ROS2 Driver launch files](https://github.com/UniversalRobots/Universal_Robots_ROS2_Driver/tree/jazzy)

robot ip-addresses:
- UR7e: ```192.168.0.1```
- UR5: ```192.168.0.2```


## 0. Set IP4 Address
navigate to settings -> network -> configure wired

set static ip4 to ```192.168.0.100```


## 1. Install ROS Jazzy and UR utilities
```sh
sudo apt install ros-jazzy-ur
```


## 2. Read and Save Calibration Data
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


## 3. Start Driver and Connect to Robot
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


## 4. Initialize Robot
**UR5** (teach panel)
- initialize robot -> turn on -> start
- run program -> load program -> "remote_control.urp" -> 

**UR7e**
- teach panel: switch to remote control (near top right corner)
```sh
ros2 service call /dashboard_client/power_on std_srvs/srv/Trigger && \
ros2 service call /dashboard_client/brake_release std_srvs/srv/Trigger
```


## 5. Read Safety Mode
```sh
ros2 topic echo /io_and_status_controller/safety_mode \
  ur_dashboard_msgs/msg/SafetyMode \
  --qos-reliability reliable \
  --qos-durability transient_local \
  --qos-depth 1 \
  --once
```


## 6. Launch MoveIt and RViz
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

