from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='bluerov_mav2ros',
            executable='node.py',
            name='bluerov_mav2ros',
            namespace='bluerov',
            output='screen'
        ),
        Node(
            package='bluerov_mav2ros',
            executable='cmd_vel_map.py',
            name='cmd_vel_map',
            namespace='bluerov',
            output='screen'
        )
    ])

