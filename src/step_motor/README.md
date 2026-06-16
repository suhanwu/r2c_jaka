# step_motor

STM32 步进电机串口控制节点。通过串口与 STM32 下位机通信，控制步进电机（夹爪）的转速、方向、角度等。同时发布夹爪开度百分比。

## 自定义消息

`step_motor/Motor.msg`:
```
uint8  id          # 电机 ID
uint16 speed       # 转速
uint8  dir         # 方向 (0: 正转, 1: 反转)
uint8  mode        # 模式
uint16 angle       # 角度
uint8  state       # 状态 (1: 请求回读)
uint8  sub_divide  # 细分
```

## 串口协议

数据帧格式：`0x7B + 9字节数据 + 校验(XOR) + 0x7D`

- **发送 (11 字节)**: `[0x7B, id, mode, dir, sub_divide, angle_H, angle_L, speed_H, speed_L, checksum, 0x7D]`
- **接收 (9 字节)**: `[0x7B, state, speed_H, speed_L, angle_31:24, angle_23:16, angle_15:8, angle_7:0, checksum]`

## 参数

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `usart_port_name` | string | `/dev/motor_serial` | 串口设备路径 |
| `serial_baud_rate` | int | `115200` | 串口波特率 |
| `gripper_state_publish_hz` | double | `10.0` | 夹爪状态发布频率 |
| `motor_id` | int | `1` | 电机 ID |

## 运行

```bash
ros2 run step_motor motor_node

# 指定串口设备
ros2 run step_motor motor_node --ros-args -p usart_port_name:=/dev/ttyUSB0
```

## 话题

| 话题 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `motor_control` | `step_motor/Motor` | 订阅 | 电机控制指令 |
| `motor_state` | `step_motor/Motor` | 发布 | 电机当前状态 |
| `/gripper_state` | `std_msgs/Float32` | 发布 | 夹爪开度 0-100% |

## 依赖

- `rclcpp`
- `serial` (本仓库的 serial_ros2)
- `std_msgs`
