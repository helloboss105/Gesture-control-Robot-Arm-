#!/usr/bin/env python3

import cv2
import mediapipe as mp

import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32MultiArray


class HandTrackerNode(Node):

    def __init__(self):
        super().__init__('hand_tracker_node')

        self.publisher_ = self.create_publisher(
            Float32MultiArray,
            '/hand_landmarks',
            10
        )

        self.timer = self.create_timer(
            0.03,
            self.process_frame
        )

        self.cap = cv2.VideoCapture(0)

        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.get_logger().info(
            "Hand Tracker Node Started"
        )

    def process_frame(self):

        success, frame = self.cap.read()

        if not success:
            return

        frame = cv2.flip(frame, 1)

        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = self.hands.process(rgb_frame)

        msg = Float32MultiArray()

        if results.multi_hand_landmarks:

            hand = results.multi_hand_landmarks[0]

            landmarks_data = []

            for lm in hand.landmark:

                landmarks_data.append(float(lm.x))
                landmarks_data.append(float(lm.y))
                landmarks_data.append(float(lm.z))

            msg.data = landmarks_data

            self.publisher_.publish(msg)

            self.mp_draw.draw_landmarks(
                frame,
                hand,
                self.mp_hands.HAND_CONNECTIONS
            )

        cv2.imshow(
            "Hand Tracking",
            frame
        )

        cv2.waitKey(1)

    def destroy_node(self):

        self.cap.release()

        cv2.destroyAllWindows()

        super().destroy_node()


def main(args=None):

    rclpy.init(args=args)

    node = HandTrackerNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()