# Copyright (c) 2026 Shoma Sato
# SPDX-License-Identifier: MIT

import time

import rclpy
from rclpy.executors import SingleThreadedExecutor
from std_msgs.msg import Int32, String

from battery_alert.battery_monitor import BatteryMonitor


def test_communication():
    rclpy.init()
    monitor = BatteryMonitor()
    tester = rclpy.create_node('battery_tester')
    executor = SingleThreadedExecutor()
    executor.add_node(monitor)
    executor.add_node(tester)

    received = []

    publisher = tester.create_publisher(
        Int32, 'battery_level', 10
    )

    tester.create_subscription(
        String,
        'battery_alert',
        lambda msg: received.append(msg.data),
        10
    )

    try:
        timeout = time.monotonic() + 10

        while (publisher.get_subscription_count() == 0 or
               monitor.publisher.get_subscription_count() == 0):
            executor.spin_once(timeout_sec=0.1)
            assert time.monotonic() < timeout, '通信接続失敗'

        for level in [20, 19, 18, 5, 4, 35, 80]:
            msg = Int32()
            msg.data = level
            publisher.publish(msg)

        timeout = time.monotonic() + 5

        while time.monotonic() < timeout:
            executor.spin_once(timeout_sec=0.1)
            if received and received[-1] == 'NORMAL':
                break

        assert received == [
            'WARNING',
            'CRITICAL',
            'CAUTION',
            'NORMAL'
        ]

    finally:
        executor.shutdown()
        monitor.destroy_node()
        tester.destroy_node()
        rclpy.shutdown()
