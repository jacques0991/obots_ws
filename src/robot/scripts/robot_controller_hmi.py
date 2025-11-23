#!/usr/bin/env python3

import rospy
from std_msgs.msg import String

class Manipulator:
    def __init__(self):
        rospy.init_node('manipulator', anonymous=True)

        # Publisher pour envoyer l'état du manipulateur
        self.state_pub = rospy.Publisher('/manipulator/state', String, queue_size=10)

        # Subscriber pour recevoir des commandes
        self.command_sub = rospy.Subscriber('/manipulator/command', String, self.command_callback)

        rospy.loginfo("Manipulator is running.")
        self.current_state = "idle"

    def command_callback(self, msg):
        """Callback pour traiter les commandes reçues."""
        command = msg.data
        rospy.loginfo(f"Received command: {command}")

        if command == "pick":
            self.pick()
        elif command == "place":
            self.place()
        elif command == "stop":
            self.stop()
        else:
            rospy.logwarn("Invalid command received.")

    def pick(self):
        """Simule l'action de prendre un objet."""
        rospy.loginfo("Picking up the object...")
        self.current_state = "picking"
        self.publish_state()

    def place(self):
        """Simule l'action de poser un objet."""
        rospy.loginfo("Placing the object...")
        self.current_state = "placing"
        self.publish_state()

    def stop(self):
        """Arrête le manipulateur."""
        rospy.loginfo("Stopping the manipulator...")
        self.current_state = "idle"
        self.publish_state()

    def publish_state(self):
        """Publie l'état actuel du manipulateur."""
        self.state_pub.publish(self.current_state)
        rospy.loginfo(f"Current state published: {self.current_state}")

    def run(self):
        """Boucle principale pour le manipulateur."""
        rate = rospy.Rate(1)  # 1 Hz
        while not rospy.is_shutdown():
            rate.sleep()

if __name__ == '__main__':
    manipulator = Manipulator()
    manipulator.run()

