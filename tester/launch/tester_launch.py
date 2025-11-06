from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='tester',
            executable='scan_node',
            name='scan_node',
            output='screen'
        ),
        Node(
            package='tester',
            executable='imu_node',
            name='imu_node',
            output='screen'
        ),
    ])

