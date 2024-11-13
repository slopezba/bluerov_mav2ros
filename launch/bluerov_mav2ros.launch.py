from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess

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
        ),
        #Lanzar el simulador de ardupilot
        # Comando de terminal usando ExecuteProcess
        ExecuteProcess(
            cmd=['sim_vehicle.py', '-v', 'ArduSub', '--model', 'JSON', '--map', '-L', 'CIRTESU', '-m', '--streamrate=-1'],
            output='screen'
        )
    ])

