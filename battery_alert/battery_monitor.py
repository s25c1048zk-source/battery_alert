# Copyright (c) 2026 Shoma Sato
# SPDX-License-Identifier: MIT

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32, String

def judge_battery(level):
    if level < 0 or level > 100:
        return 'ERROR'
    elif level <= 5:
        return 'CRITICAL'
    elif level <= 20:
        return 'WARNING'
    elif level <= 50:
        return 'CAUTION'
    else:
        return 'NORMAL'
class BatteryMonitor(Node):

    def __init__(self):
        super().__init__('battery_monitor')
        self.previous_result = None
        self.publisher = self.create_publisher(
            String,
            'battery_alert',
            10
        )
        self.subscription = self.create_subscription(
            Int32,
            'battery_level',
            self.receive_battery,
            10
        )

    def receive_battery(self, msg):
        level = msg.data
        result = judge_battery(level)
        if result == self.previous_result:
            return

        self.previous_result = result
        alert = String()
        alert.data = result
        self.publisher.publish(alert)
        self.get_logger().info(f'{level}% : {result}')
def main(args=None):
    rclpy.init(args=args)
    node = BatteryMonitor()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
