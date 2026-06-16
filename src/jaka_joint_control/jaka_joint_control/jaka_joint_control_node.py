#!/usr/bin/env python3

from __future__ import annotations

from typing import Sequence

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


class JakaJointControl(Node):
    def __init__(self) -> None:
        super().__init__('jaka_joint_control')

        self.declare_parameter('robot_ip', '192.168.2.222')
        self.declare_parameter('robot_id', 0)
        self.declare_parameter('step_num', 1)
        self.declare_parameter('do_info', [0, 0, 0])
        self.declare_parameter('enable_servo_on_start', True)
        self.declare_parameter('servo_enable_is_block', False)
        self.declare_parameter('topic_name', 'robot_command_servo_j')

        self._robot_ip = str(self.get_parameter('robot_ip').value)
        self._robot_id = int(self.get_parameter('robot_id').value)
        self._step_num = max(1, int(self.get_parameter('step_num').value))
        self._do_info = [int(v) for v in self.get_parameter('do_info').value]
        self._enable_servo_on_start = bool(self.get_parameter('enable_servo_on_start').value)
        self._servo_enable_is_block = bool(self.get_parameter('servo_enable_is_block').value)
        topic_name = str(self.get_parameter('topic_name').value)

        self._servo_enabled = False
        self._robot = self._init_robot(self._robot_ip)
        self._joint_names = [f'joint_{i}' for i in range(1, 7)]

        self._joint_position_pub = self.create_publisher(
            JointState,
            '/jaka_driver/joint_position',
            10,
        )
        self._joint_state_timer = self.create_timer(0.1, self._publish_joint_position)

        self.create_subscription(JointState, topic_name, self._servo_j_callback, 10)
        self.get_logger().info(f'Subscribed topic: {topic_name}')
        self.get_logger().info('Publishing topic: /jaka_driver/joint_position (10 Hz)')

    def _init_robot(self, robot_ip: str):
        try:
            import jkrc
        except ImportError as exc:
            self.get_logger().error('Failed to import jkrc. Please ensure JAKA Python SDK is installed.')
            raise exc

        robot = jkrc.RC(robot_ip)

        ret = robot.login()
        self._ensure_ok(ret, 'login')

        ret = robot.power_on()
        self._ensure_ok(ret, 'power_on')

        ret = robot.enable_robot()
        self._ensure_ok(ret, 'enable_robot')

        if self._enable_servo_on_start:
            ret = robot.servo_move_enable(True, self._servo_enable_is_block, self._robot_id)
            self._ensure_ok(ret, 'servo_move_enable(True)')
            self._servo_enabled = True

        self.get_logger().info(
            f'Robot connected and ready. ip={robot_ip}, robot_id={self._robot_id}, '
            f'step_num={self._step_num}, do_info={self._do_info}'
        )
        return robot

    def _ensure_ok(self, ret: Sequence, stage: str) -> None:
        if len(ret) == 0 or ret[0] != 0:
            raise RuntimeError(f'{stage} failed: {ret}')

    def _servo_j_callback(self, msg: JointState) -> None:
        if len(msg.position) < 6:
            self.get_logger().warning(
                f'Ignore command: expected >=6 joint values, got {len(msg.position)}.'
            )
            return

        if not self._servo_enabled:
            self.get_logger().warning('Servo mode is not enabled, command dropped.')
            return

        joint_pos = [float(v) for v in msg.position[:6]]
        move_mode_abs = 0  # 绝对值方式

        try:
            ret = self._robot.servo_j(
                joint_pos,
                move_mode_abs,
                self._step_num,
                self._do_info,
                self._robot_id,
            )
        except Exception as exc:  # noqa: BLE001
            self.get_logger().error(f'servo_j call exception: {exc}')
            return

        if len(ret) > 0 and ret[0] == 0:
            queue_len = ret[1] if len(ret) > 1 else 'N/A'
            self.get_logger().debug(f'servo_j success, queue_len={queue_len}')
        else:
            self.get_logger().error(f'servo_j failed: {ret}')

    def _publish_joint_position(self) -> None:
        try:
            ret = self._robot.get_joint_position()
        except Exception as exc:  # noqa: BLE001
            self.get_logger().error(f'get_joint_position call exception: {exc}')
            return

        err_code, joints = self._parse_joint_position(ret)
        if err_code != 0:
            self.get_logger().error(f'get_joint_position failed: {ret}')
            return

        if len(joints) < 6:
            self.get_logger().warning(
                f'get_joint_position returned insufficient joints: {len(joints)}'
            )
            return

        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = list(self._joint_names)
        msg.position = [float(v) for v in joints[:6]]
        self._joint_position_pub.publish(msg)

    @staticmethod
    def _parse_joint_position(ret) -> tuple[int, list[float]]:
        if not isinstance(ret, (list, tuple)) or len(ret) == 0:
            return -1, []

        err_code = int(ret[0])
        if err_code != 0:
            return err_code, []

        if len(ret) < 2:
            return 0, []

        joint_data = ret[1]
        if isinstance(joint_data, (list, tuple)):
            return 0, [float(v) for v in joint_data]

        if hasattr(joint_data, 'jVal'):
            j_val = getattr(joint_data, 'jVal')
            if isinstance(j_val, (list, tuple)):
                return 0, [float(v) for v in j_val]

        return 0, []

    def destroy_node(self) -> bool:
        try:
            if self._robot is not None:
                if self._servo_enabled:
                    ret = self._robot.servo_move_enable(False, self._servo_enable_is_block, self._robot_id)
                    if len(ret) > 0 and ret[0] == 0:
                        self.get_logger().info('Servo mode disabled on shutdown.')
                    else:
                        self.get_logger().warning(f'Failed to disable servo mode on shutdown: {ret}')
                    self._servo_enabled = False
                self._robot.logout()
                self.get_logger().info('Robot logout done.')
        except Exception as exc:  # noqa: BLE001
            self.get_logger().warning(f'Shutdown cleanup warning: {exc}')
        return super().destroy_node()


def main(args=None) -> None:
    rclpy.init(args=args)
    node = JakaJointControl()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
