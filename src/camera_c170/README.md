# camera_c170

ROS 2 Humble 双 Logitech C170 USB 摄像头启动包。

## 功能
- 启动两个 `usb_cam` 节点；
- 默认发布参数：`640x480 @ 30 FPS`；
- 分别发布：
  - `/camera_wrist/image_raw` 与 `/camera_wrist/camera_info`
  - `/camera_top/image_raw` 与 `/camera_top/camera_info`

## 依赖
```bash
sudo apt install ros-humble-usb-cam
```

## 编译
```bash
cd ~/Step_Motor_ROS2
colcon build --packages-select camera_c170
source install/setup.bash
```

## 运行
```bash
ros2 launch camera_c170 dual_c170.launch.py
```

如果设备号不是 `/dev/video0` 和 `/dev/video2`，可覆盖参数：

```bash
ros2 launch camera_c170 dual_c170.launch.py \
  camera0_device:=/dev/video0 \
  camera1_device:=/dev/video1
```

## 查看话题
```bash
ros2 topic hz /camera_wrist/image_raw
ros2 topic hz /camera_top/image_raw
ros2 topic echo /camera_wrist/camera_info --once
ros2 topic echo /camera_top/camera_info --once
```

> `config/camera*_calibration.yaml` 是占位内参，建议后续用标定结果替换。
