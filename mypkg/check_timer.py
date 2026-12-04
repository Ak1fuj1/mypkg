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

    def measure(self, period_ns):
        self.trial += 1
        self.pub_count = 0
        self.sub_count = 0

        self.timer.timer_period_ns = period_ns

        duration = max(1000000000, period_ns * 100)

        start = time.perf_counter_ns()
        self.timer.reset()

        while time.perf_counter_ns() - start < duration:
            rclpy.spin_once(self, timeout_sec=0.001)

        self.timer.cancel()
        elapsed = time.perf_counter_ns() - start

        # 未処理の受信メッセージを最大20ms待つ
        deadline = time.perf_counter_ns() + 20000000

        while self.sub_count < self.pub_count:
            if time.perf_counter_ns() >= deadline:
                break

            rclpy.spin_once(self, timeout_sec=0.001)

        expected = max(1, elapsed // period_ns)

        pub_rate = self.pub_count / expected

        sub_rate = (
            self.sub_count / self.pub_count
            if self.pub_count > 0 else 0
        )

        success = pub_rate >= 0.99 and sub_rate >= 0.99

        status = "PASS" if success else "FAIL"

        #print(
        #    f"[{status}] "
        #    f"{period_ns:>10} ns | "
        #    f"Timer: {pub_rate:>7.2%} | "
        #    f"Delivery: {sub_rate:>7.2%}",
        #    flush=True
        #)

        return success

def binary_search(measure, low=1, high=100000000,
                  tolerance=1000):

    if not measure(high):
        return None

    if measure(low):
        return low

    while high - low > tolerance:
        mid = (low + high) // 2

        if measure(mid):
            high = mid
        else:
            low = mid

    return high



def main():
    rclpy.init()
    node = checktimer()

    try:
        deadline = time.monotonic() + 5

        while node.pub.get_subscription_count() == 0:
            if time.monotonic() >= deadline:
                raise RuntimeError("Connection timeout")

            rclpy.spin_once(node, timeout_sec=0.01)

        result = binary_search(node.measure)

        print("\n===== RESULT =====")

        if result is None:
            print("No stable period found.")
        else:
            print(f"Period : {result} ns")
            print(f"Period : {result / 1000:.3f} us")
            print(f"Rate   : {1e9 / result:.2f} Hz")

    finally:
        node.destroy_node()
        rclpy.shutdown()