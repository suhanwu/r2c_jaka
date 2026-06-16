# wheeltec_robot_keyboard

步进电机键盘调试工具。通过终端键盘实时控制步进电机，用于调试和测试。

## 键盘映射

```
   q    w        r
   a    s    d   f
   z    x        v

q/a  : 增大/减小分辨率步长
r/v  : 增大/减小电机 ID
w    : 增加转速
x    : 减小转速
s    : 停止
d    : 切换正反转方向
z    : 切换细分 (1/2/4/8/16/32)
f    : 请求电机回读状态
CTRL-C: 退出
```

## 运行

```bash
ros2 run wheeltec_robot_keyboard wheeltec_keyboard
```

## 话题

| 话题 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `motor_control` | `step_motor/Motor` | 发布 | 键盘控制的电机指令 |

## 依赖

- `rclpy`
- `step_motor` (消息类型)
