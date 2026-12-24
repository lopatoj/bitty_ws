cmake_minimum_required(VERSION 3.28)

include(cmake/modules.cmake)
find_package(Zephyr REQUIRED HINTS $ENV{ZEPHYR_BASE})
project(bitty_firmware LANGUAGES C)

find_package(ament_cmake REQUIRED)
find_package(bitty_test_lib REQUIRED)

target_sources(app PRIVATE src/main.c)
target_link_libraries(app PRIVATE bitty_test_lib::bitty_test_lib)

install(FILES ${CMAKE_BINARY_DIR}/zephyr/zephyr.uf2
  DESTINATION share/${PROJECT_NAME}/firmware
  RENAME ${PROJECT_NAME}.uf2)
install(DIRECTORY launch DESTINATION share/${PROJECT_NAME})

ament_package()
