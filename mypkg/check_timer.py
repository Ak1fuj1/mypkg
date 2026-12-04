# SPDX-FileCopyrightText: 2026 Akito Sudo
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import UInt64
import time


class checktimer(Node):
    def __init__(self):
        super().__init__("checktimer")

        self.pub_count = 0
        self.sub_count = 0
        self.trial = 0

        self.pub = self.create_publisher(
            UInt64, "benchmark", 10
        )

        self.sub = self.create_subscription(
            UInt64, "benchmark", self.sub_cb, 10
        )

        self.timer = self.create_timer(
            0.000000001, self.pub_cb
        )
        self.timer.cancel()

    def pub_cb(self):
        msg = UInt64()
        msg.data = self.trial

        self.pub.publish(msg)
        self.pub_count += 1

    def sub_cb(self, msg):
        if msg.data == self.trial:
            self.sub_count += 1

    def measure(self):
        self.trial += 1
        self.pub_count = 0
        self.sub_count = 0

        start = time.perf_counter_ns()
        self.timer.reset()

        while time.perf_counter_ns() - start < 1000000000:
            rclpy.spin_once(self, timeout_sec=0.001)

        self.timer.cancel()
        end = time.perf_counter_ns()

        elapsed = end - start
        period = self.timer.timer_period_ns

        expected = elapsed / period

        pub_rate = self.pub_count / expected

        sub_rate = (
            self.sub_count / self.pub_count
            if self.pub_count > 0 else 0
        )

        print(f"Period   : {period} ns")
        print(f"Expected : {expected:.0f}")
        print(f"Publish  : {self.pub_count}")
        print(f"Subscribe: {self.sub_count}")
        print(f"Timer    : {pub_rate:.2%}")
        print(f"Delivery : {sub_rate:.2%}")
        print("------------------------")

        return pub_rate >= 0.99 and sub_rate >= 0.99


def main():
    rclpy.init()
    node = checktimer()

    try:
        # PublisherとSubscriberの接続を待つ
        deadline = time.monotonic() + 5

        while node.pub.get_subscription_count() == 0:
            if time.monotonic() >= deadline:
                raise RuntimeError("Connection timeout")

            rclpy.spin_once(node, timeout_sec=0.01)

        # 探索上限：0.1秒
        while node.timer.timer_period_ns <= 100000000:
            if node.measure():
                print("Minimum period found!")
                break

            node.timer.timer_period_ns *= 10
        else:
            print("No suitable period found.")

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()