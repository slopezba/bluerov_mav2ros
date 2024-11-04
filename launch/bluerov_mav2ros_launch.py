from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='bluerov_mav2ros',
            executable='node.py',
            name='bluerov2_node',
            namespace='bluerov2',
            output='screen'
        )
    ])

