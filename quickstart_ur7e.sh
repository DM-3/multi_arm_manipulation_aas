echo "> waiting for dashboard server"
nc -vz 192.168.0.1 29999

echo "> launching UR driver" 
gnome-terminal -- bash -c "ros2 launch ur_robot_driver ur_control.launch.py \
  ur_type:=ur7e \
  robot_ip:=192.168.0.1 \
  use_mock_hardware:=false \
  initial_joint_controller:=scaled_joint_trajectory_controller \
  headless_mode:=true \
  launch_rviz:=false; exec bash"

echo "> initializing robot"
ros2 service call /dashboard_client/power_on std_srvs/srv/Trigger && \
ros2 service call /dashboard_client/brake_release std_srvs/srv/Trigger && \
ros2 service call /io_and_status_controller/resend_robot_program std_srvs/srv/Trigger && \
echo "> launching MoveIt and RViz" && \
ros2 launch ur_moveit_config ur_moveit.launch.py \
  ur_type:=ur7e \
  launch_rviz:=true

