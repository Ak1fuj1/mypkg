# check timerパッケージ
![test](https://github.com/Ak1fuj1/robosys2026/actions/workflows/test.yml/badge.svg)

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
- 実行方法
    `ros2 launch mypkg check_timer.launch.py`

### 必要なソフトウェア
- Python
  - テスト済みバージョン: 3.10~3.14

### テスト環境
- ubuntu 24.04.1 LTS

### ライセンス
- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Akito Sudo