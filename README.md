# check timerパッケージ
![test](https://github.com/Ak1fuj1/mypkg/actions/workflows/test.yml/badge.svg)

ごくわずかな時間間隔から徐々に間隔を大きくし、トピックのパブリッシュとサブスクライブの最小時間を探索するノード

## インストール方法
```
$ mkdir ros2_ws
$ cd ros2_ws
$ git clone https://github.com/Ak1fuj1/mypkg
$ colcon build
$ source ~/ros2_ws/install/setup.bash
```

## 使い方
- 実行方法\
    `ros2 launch mypkg check_timer.launch.py`

- 実行例
    ```
    $ ros2 launch mypkg check_timer.launch.py

    [check_timer-1] ------------------------
    [check_timer-1] Period   : 1000000 ns
    [check_timer-1] Expected : 1000
    [check_timer-1] Publish  : 986
    [check_timer-1] Subscribe: 985
    [check_timer-1] Timer    : 98.56%
    [check_timer-1] Delivery : 99.90%
    [check_timer-1] ------------------------

    ```
- 注意事項
    環境によっては最小時間を探索することができない場合があります。\
    また、10倍おきに探索しているため、正確な最小時間を得られるわけではありません。

### 必要なソフトウェア
- Python
  - テスト済みバージョン: 3.10~3.14

### テスト環境
- ubuntu 24.04.1 LTS

### ライセンス
- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Akito Sudo