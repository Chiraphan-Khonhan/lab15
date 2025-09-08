#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import rospy
from std_msgs.msg import Int16

def callback(msg):
    rospy.loginfo(f"Received from /box: {msg.data}")

rospy.init_node('receiver_node', anonymous=True)
sub = rospy.Subscriber('/box', Int16, callback, queue_size=10)
rospy.spin()

