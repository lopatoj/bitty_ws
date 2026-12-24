from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    EmitEvent,
    ExecuteProcess,
    RegisterEventHandler,
)
from launch.event_handlers import OnProcessExit
from launch.events import Shutdown
from launch.substitutions import (
    FindExecutable,
    LaunchConfiguration,
    PathJoinSubstitution,
)
from launch_ros.substitutions import FindPackageShare

PKG = "bitty_firmware"


def generate_launch_description():
    flash = ExecuteProcess(
        cmd=[
            LaunchConfiguration("picotool"),
            "load",
            "-x",
            "-f",
            LaunchConfiguration("uf2"),
        ],
        output="screen",
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "uf2",
                default_value=PathJoinSubstitution(
                    [FindPackageShare(PKG), "firmware", f"{PKG}.uf2"]
                ),
                description="UF2 image to flash",
            ),
            DeclareLaunchArgument(
                "picotool",
                default_value=FindExecutable(name="picotool"),
                description="picotool executable (default: found on PATH, e.g. via picotool_vendor)",
            ),
            flash,
            RegisterEventHandler(
                OnProcessExit(
                    target_action=flash, on_exit=[EmitEvent(event=Shutdown())]
                )
            ),
        ]
    )
