#!/usr/bin/env python3

import rclpy

from rclpy.node import Node

from std_msgs.msg import Float32MultiArray

from geometry_msgs.msg import PoseStamped


class HandPoseNode(Node):

    def __init__(self):

        super().__init__('hand_pose_node')

        self.subscription = self.create_subscription(
            Float32MultiArray,
            '/hand_landmarks',
            self.landmark_callback,
            10
        )

        self.publisher = self.create_publisher(
            PoseStamped,
            '/target_pose',
            10
        )

        self.get_logger().info(
            'Hand Pose Node Started'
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

            landmarks.append((x, y, z))

        wrist = landmarks[0]

        hand_x = wrist[0]
        hand_y = wrist[1]
        hand_z = wrist[2]

        robot_x = self.map_x(hand_x)
        robot_y = self.map_y(hand_y)
        robot_z = self.map_z(hand_z)

        pose_msg = PoseStamped()

        pose_msg.header.stamp = (
            self.get_clock().now().to_msg()
        )

        pose_msg.header.frame_id = "world"

        pose_msg.pose.position.x = robot_x
        pose_msg.pose.position.y = robot_y
        pose_msg.pose.position.z = robot_z

        pose_msg.pose.orientation.x = 0.0
        pose_msg.pose.orientation.y = 0.0
        pose_msg.pose.orientation.z = 0.0
        pose_msg.pose.orientation.w = 1.0

        self.publisher.publish(
            pose_msg
        )

    def map_x(self, x):

        return 0.2 + (x * 0.5)

    def map_y(self, y):

        return (0.5 - y) * 0.6

    def map_z(self, z):

        z = max(min(z, 0.3), -0.3)

        return 0.35 + z

def main(args=None):

    rclpy.init(args=args)

    node = HandPoseNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()