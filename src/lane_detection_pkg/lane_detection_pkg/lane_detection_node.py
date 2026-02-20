import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import tensorflow as tf
import numpy as np
import cv2


class LaneDetection(Node):

    def __init__(self):
        super().__init__('lane_detection_node')  # ✅ CORRECT NODE NAME

        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.listener_callback,
            10)

        self.publisher_ = self.create_publisher(Image, '/lane/image', 10)
        self.bridge = CvBridge()

        # ✅ LOAD YOUR MODEL
        self.model = tf.keras.models.load_model('/home/sandy/model.h5')
        self.get_logger().info("Model loaded successfully!")

    def detect_lanes(self, frame):

        # Resize to match model input (CHANGE if needed)
        img = cv2.resize(frame, (224, 224))
        img = img / 255.0
        img = np.expand_dims(img, axis=0)

        prediction = self.model.predict(img, verbose=0)

        # ⚠️ This depends on your model output
        # Example: segmentation mask
        mask = prediction[0]

        mask = (mask > 0.5).astype(np.uint8) * 255
        mask = cv2.resize(mask, (frame.shape[1], frame.shape[0]))

        # Convert mask to 3 channels
        mask_colored = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)

        # Overlay mask on original frame
        output = cv2.addWeighted(frame, 1.0, mask_colored, 0.5, 0)

        return output

    def listener_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')

        output = self.detect_lanes(frame)

        out_msg = self.bridge.cv2_to_imgmsg(output, encoding='bgr8')
        self.publisher_.publish(out_msg)


def main(args=None):
    rclpy.init(args=args)
    node = LaneDetection()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
