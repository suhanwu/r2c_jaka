cmake_minimum_required(VERSION 3.8)
project(jaka_joint_control)

find_package(ament_cmake REQUIRED)

install(PROGRAMS
  jaka_joint_control/jaka_joint_control_node.py
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
