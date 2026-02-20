import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2


class VideoPublisher(Node):

    def __init__(self):
        super().__init__('video_publisher')   # ✅ CORRECT NODE NAME

        self.publisher_ = self.create_publisher(Image, '/camera/image_raw', 10)
        self.bridge = CvBridge()

        # ✅ YOUR VIDEO PATH HERE
        self.cap = cv2.VideoCapture('/home/sandy/input_video.mp4')

        if not self.cap.isOpened():
            self.get_logger().error("Cannot open video file!")
            return

        self.timer = self.create_timer(0.03, self.timer_callback)

    def timer_callback(self):
        ret, frame = self.cap.read()

        if ret:
            msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
            self.publisher_.publish(msg)
        else:
            # restart video when finished
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)


def main(args=None):
    rclpy.init(args=args)
    node = VideoPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
