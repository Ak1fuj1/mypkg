import launch
import launch_ros.actions


def generate_launch_description():
    timer = launch_ros.actions.Node(
        package='mypkg',
        executable='check_timer',
        output='screen'       #ログを端末に出すための設定
        )
    return launch.LaunchDescription([timer])