#!/usr/bin/env python3

import rclpy

from rclpy.node import Node

from std_msgs.msg import (
    Float32MultiArray,
    String
)


class GestureClassifierNode(Node):

    def __init__(self):

        super().__init__(
            'gesture_classifier_node'
        )

        self.subscription = self.create_subscription(
            Float32MultiArray,
            '/hand_landmarks',
            self.landmark_callback,
            10
        )

        self.publisher = self.create_publisher(
            String,
            '/gesture_command',
            10
        )

        self.get_logger().info(
            'Gesture Classifier Started'
        )

    def landmark_callback(self, msg):

        data = msg.data

        if len(data) != 63:
            return

        landmarks = []

        for i in range(21):

            x = data[i * 3]
            y = data[i * 3 + 1]
            z = data[i * 3 + 2]

            landmarks.append(
                (x, y, z)
            )

        gesture = self.detect_gesture(
            landmarks
        )

        gesture_msg = String()

        gesture_msg.data = gesture

        self.publisher.publish(
            gesture_msg
        )

        self.get_logger().info(
            f'Gesture: {gesture}'
        )

    def finger_open(self, tip_id, pip_id, landmarks):

        tip_y = landmarks[tip_id][1]

        pip_y = landmarks[pip_id][1]

        return tip_y < pip_y

    def detect_gesture(self, landmarks):

        index_open = self.finger_open(
            8, 6, landmarks
        )

        middle_open = self.finger_open(
            12, 10, landmarks
        )

        ring_open = self.finger_open(
            16, 14, landmarks
        )

        pinky_open = self.finger_open(
            20, 18, landmarks
        )

        if (
            index_open and
            middle_open and
            ring_open and
            pinky_open
        ):
            return "OPEN_HAND"

        if (
            not index_open and
            not middle_open and
            not ring_open and
            not pinky_open
        ):
            return "FIST"

        if (
            index_open and
            not middle_open and
            not ring_open and
            not pinky_open
        ):
            return "POINT"

        return "UNKNOWN"


def main(args=None):

    rclpy.init(args=args)

    node = GestureClassifierNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()