import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16

class Listener(Node):
    def __init__(self):
        super().__init__("listener")
        self.sub = self.create_subscription(Int16, "countup", self.cb, 10) 
        
    def cb(self, msg):
        self.get_logger().info("Listen: %d" % msg.data)
        

#rclpy.init()
#node = Node("listener")


#def cb(msg):                                           #メッセージが届くたびに呼ばれる
#    node.get_logger().info("Listen: %d" % msg.data)    #msgの中身をログとして表示


def main():
    rclpy.init()
    node = Listener()
    #sub = node.create_subscription(Int16, "countup", node.cb, 10)  #型、トピック名、コールバック、キュー長
    rclpy.spin(node)
