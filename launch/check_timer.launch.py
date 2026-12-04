# SPDX-FileCopyrightText: 2026 Akito Sudo
# SPDX-License-Identifier: BSD-3-Clause

import launch
import launch_ros.actions


def generate_launch_description():
    timer = launch_ros.actions.Node(
        package='mypkg',
        executable='check_timer',
        output='screen'       #ログを端末に出すための設定
        )
    return launch.LaunchDescription([timer])