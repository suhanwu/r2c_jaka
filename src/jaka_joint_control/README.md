# jaka_joint_control

JAKA 机械臂 servo_j 关节控制节点。通过 TCP 连接 JAKA 控制器，接收 JointState 指令并调用 SDK 的 `servo_j` 接口执行。

## 功能

- 启动时自动登录、上电、使能机器人
- 订阅 JointState 话题，将 joint 位置指令下发到机械臂
- 以 10 Hz 频率回读并发布当前关节位置
- 关闭时自动退出伺服模式并注销

## 参数

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `robot_ip` | string | `192.168.2.222` | JAKA 控制器 IP 地址 |
| `robot_id` | int | `0` | JAKA SDK 的 robot_id 参数 |
| `step_num` | int | `1` | servo_j 的插值步数 |
| `do_info` | int[3] | `[0, 0, 0]` | servo_j 的 DO 信息 |
| `enable_servo_on_start` | bool | `true` | 启动时是否进入伺服模式 |
| `servo_enable_is_block` | bool | `false` | 伺服使能是否为阻塞调用 |
| `topic_name` | string | `robot_command_servo_j` | 订阅的 JointState 话题名 |

## 运行

```bash
# 使用默认参数
ros2 launch jaka_joint_control jaka_joint_control.launch.py

# 指定 IP 和话题名
ros2 launch jaka_joint_control jaka_joint_control.launch.py \
  robot_ip:=192.168.1.100 \
  topic_name:=my_joint_command
```

## 话题

| 话题 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `robot_command_servo_j` (可配置) | `sensor_msgs/JointState` | 订阅 | 6 关节目标位置 |
| `/jaka_driver/joint_position` | `sensor_msgs/JointState` | 发布 | 当前关节位置 (10 Hz) |

## 依赖

- JAKA Python SDK (`jkrc`)
- `rclpy`
- `sensor_msgs`
