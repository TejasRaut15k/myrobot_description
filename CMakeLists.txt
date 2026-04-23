cmake_minimum_required(VERSION 3.8)
project(myrobot_description)

find_package(ament_cmake REQUIRED)

install(DIRECTORY
  urdf
  meshes
  launch
  rviz
  images
  config
  worlds
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
