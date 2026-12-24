include(FetchContent)

FetchContent_Declare(cmsis_6
  GIT_REPOSITORY https://github.com/zephyrproject-rtos/cmsis_6
  GIT_TAG        1c1840af7a7e757d6e2fec3ddb0e5ce0dfcc93c8
  SOURCE_SUBDIR  _none_)
FetchContent_Declare(hal_rpi_pico
  GIT_REPOSITORY https://github.com/zephyrproject-rtos/hal_rpi_pico
  GIT_TAG        2e9dbf14fa56e5907aefb07e8e75010ec5210946
  SOURCE_SUBDIR  _none_)
FetchContent_MakeAvailable(cmsis_6 hal_rpi_pico)

set(ZEPHYR_MODULES ${cmsis_6_SOURCE_DIR} ${hal_rpi_pico_SOURCE_DIR})
