# Autonomous Differential-Drive Robot (ROS 2 + Gazebo)

A mobile differential-drive robot, simulated in **Gazebo Harmonic** and
controlled via **ROS 2 Humble**. It detects obstacles with an ultrasonic
sensor and avoids them autonomously.

## Features
- Differential-drive robot (2 driven wheels + caster), described in SDF
- Velocity control (DiffDrive plugin + ros_gz_bridge)
- Ultrasonic sensor (perception)
- Autonomous obstacle avoidance (perception → decision → action)

## Tech stack
- ROS 2 Humble · Gazebo Harmonic · Python (rclpy)

## How to run
\`\`\`bash
gz sim -r worlds/test.sdf
ros2 run ros_gz_bridge parameter_bridge /cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist
python3 scripts/test1.py
\`\`\`

## Project structure
- `description/` — robot model (SDF)
- `worlds/` — Gazebo worlds
- `scripts/` — Python control nodes
