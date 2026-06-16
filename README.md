# r2c_jaka

基于 ROS 2 Humble 的 JAKA 机械臂 + 步进电机夹爪 + 双目视觉集成项目。

## 整体架构

```
┌──────────────────────────────────────────────────────────┐
│  camera_c170 (双 Logitech C170 USB 摄像头)                 │
│  ├── /camera_wrist/image_raw  (腕部相机)                  │
│  └── /camera_top/image_raw    (顶部相机)                  │
├──────────────────────────────────────────────────────────┤
│  jaka_joint_control (JAKA 机械臂伺服关节控制)              │
│  ├── 订阅: robot_command_servo_j  (JointState)            │
│  └── 发布: /jaka_driver/joint_position (JointState)       │
├──────────────────────────────────────────────────────────┤
│  step_motor (STM32 步进电机 / 夹爪控制)                    │
│  ├── 订阅: motor_control (Motor)                          │
│  ├── 发布: motor_state (Motor)                            │
│  └── 发布: /gripper_state (Float32, 0-100% 开度)          │
├──────────────────────────────────────────────────────────┤
│  wheeltec_robot_keyboard (键盘调试工具)                    │
│  └── 发布: motor_control (Motor)                          │
└──────────────────────────────────────────────────────────┘
```

## 包列表

| 包名 | 语言 | 说明 |
|------|------|------|
| `camera_c170` | Python | 双 C170 USB 摄像头启动包 |
| `jaka_joint_control` | Python | JAKA 机械臂 servo_j 关节控制节点 |
| `serial` | C++ | 跨平台串口通信库 (ROS 2 移植版) |
| `step_motor` | C++ | 步进电机 / 夹爪串口控制节点 |
| `wheeltec_robot_keyboard` | Python | 步进电机键盘调试工具 |

> `jaka_control` 为外部依赖包，不在本仓库源码中。`camera_and_motor.launch.py` 会引用其 launch 文件。

## 依赖

### 系统依赖
```bash
# ROS 2 Humble (rclcpp, rclpy, std_msgs, sensor_msgs)
# usb_cam (用于 camera_c170)
sudo apt install ros-humble-usb-cam
```

### Python 依赖
```bash
pip install pyserial
```

### JAKA SDK
`jaka_joint_control` 依赖 JAKA Python SDK (`jkrc`)，请确保已安装。

## 编译

```bash
cd r2c_jaka
colcon build
source install/setup.bash
```

单独编译某个包：
```bash
colcon build --packages-select step_motor
colcon build --packages-select jaka_joint_control
colcon build --packages-select camera_c170
```

## 运行

### 1. 启动摄像头
```bash
ros2 launch camera_c170 dual_c170.launch.py
```
指定设备号：
```bash
ros2 launch camera_c170 dual_c170.launch.py \
  camera0_device:=/dev/video0 \
  camera1_device:=/dev/video1
```

### 2. 启动步进电机节点
```bash
ros2 run step_motor motor_node --ros-args -p usart_port_name:=/dev/motor_serial
```

### 3. 启动 JAKA 机械臂控制
```bash
ros2 launch jaka_joint_control jaka_joint_control.launch.py \
  robot_ip:=192.168.2.222
```

### 4. 键盘调试步进电机
```bash
ros2 run wheeltec_robot_keyboard wheeltec_keyboard
```

### 5. 一键启动全部（摄像头 + 电机 + JAKA）
```bash
ros2 launch camera_c170 camera_and_motor.launch.py
```

## 常用调试命令

```bash
# 查看话题发布频率
ros2 topic hz /camera_wrist/image_raw

# 查看电机状态
ros2 topic echo motor_state

# 查看夹爪开度
ros2 topic echo /gripper_state

# 查看 JAKA 关节位置
ros2 topic echo /jaka_driver/joint_position

# 发送关节指令
ros2 topic pub robot_command_servo_j sensor_msgs/msg/JointState \
  "{position: [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]}"
```

## 话题总览

| 话题 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `/camera_wrist/image_raw` | `sensor_msgs/Image` | 发布 | 腕部相机图像 |
| `/camera_top/image_raw` | `sensor_msgs/Image` | 发布 | 顶部相机图像 |
| `robot_command_servo_j` | `sensor_msgs/JointState` | 订阅 | JAKA 关节指令输入 |
| `/jaka_driver/joint_position` | `sensor_msgs/JointState` | 发布 | JAKA 当前关节位置(10Hz) |
| `motor_control` | `step_motor/Motor` | 订阅 | 步进电机控制指令 |
| `motor_state` | `step_motor/Motor` | 发布 | 步进电机当前状态 |
| `/gripper_state` | `std_msgs/Float32` | 发布 | 夹爪开度百分比 (0-100) |
