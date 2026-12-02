echo "> launching UR driver"
gnome-terminal -- bash -c "ros2 launch ur_robot_driver ur_control.launch.py \
  ur_type:=ur5 \
  robot_ip:=192.168.0.2 \
  use_mock_hardware:=false \
  initial_joint_controller:=scaled_joint_trajectory_controller \
  headless_mode:=false \
  launch_rviz:=false; exec bash"

mkdir helpers/build
cmake -S helpers -B helpers/build &&
  cmake --build helpers/build &&
  helpers/build/launch_ec 192.168.0.2 "/programs/remote_control.urp"

echo "> launching MoveIt and RViz" &&
  ros2 launch ur_moveit_config ur_moveit.launch.py \
    ur_type:=ur5 \
    launch_rviz:=true
