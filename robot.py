import pybullet as p

import time

import pybullet_data

p.connect(p.GUI)

p.configureDebugVisualizer(p.COV_ENABLE_KEYBOARD_SHORTCUTS, 0)

p.setAdditionalSearchPath(pybullet_data.getDataPath())

p.setGravity(0, 0, -50)

plane = p.loadURDF("plane.urdf")

robot = p.loadURDF("r2d2.urdf", [0, 0, 1])
robot2 = p.loadURDF("r2d2.urdf", [2, 0, 1])

#p.loadURDF("cube.urdf", [2, 0, 1])

# Get number of joints for each robot
num_joints_robot1 = p.getNumJoints(robot)
num_joints_robot2 = p.getNumJoints(robot2)

# Initialize joint positions
robot_arm_angles = [0, 0]  # [left arm, right arm]
robot2_arm_angles = [0, 0]  # [left arm, right arm]
robot_gripper_angle = 0  # Gripper state
robot2_gripper_angle = 0  # Gripper state

# Joint control parameters
arm_speed = 0.05
arm_min_angle = -1.57  # -90 degrees
arm_max_angle = 1.57   # 90 degrees
gripper_speed = 0.1
gripper_min_angle = -0.5  # Closed
gripper_max_angle = 0.5   # Open

while True:
    p.stepSimulation()

    time.sleep(1 / 241)

    keys = p.getKeyboardEvents()

    vx2 = 0
    vy2 = 0
    speed2 = 1

    if p.B3G_LEFT_ARROW in keys:
        vx2 = speed2

    if p.B3G_RIGHT_ARROW in keys:
        vx2 = -speed2

    if p.B3G_UP_ARROW in keys:
        vy2 = speed2

    if p.B3G_DOWN_ARROW in keys:
        vy2 = -speed2

    p.resetBaseVelocity(robot, linearVelocity=[vx2, vy2, 0])

    # Robot 1 arm controls - 'e' to extend, 'r' to retract
    if ord('e') in keys:
        robot_arm_angles[0] = min(robot_arm_angles[0] + arm_speed, arm_max_angle)
        robot_arm_angles[1] = min(robot_arm_angles[1] + arm_speed, arm_max_angle)

    if ord('r') in keys:
        robot_arm_angles[0] = max(robot_arm_angles[0] - arm_speed, arm_min_angle)
        robot_arm_angles[1] = max(robot_arm_angles[1] - arm_speed, arm_min_angle)

    # Robot 1 gripper controls - 'q' to open, 'z' to close
    if ord('q') in keys:
        robot_gripper_angle = min(robot_gripper_angle + gripper_speed, gripper_max_angle)

    if ord('z') in keys:
        robot_gripper_angle = max(robot_gripper_angle - gripper_speed, gripper_min_angle)

    # Control arm and gripper joints for robot 1
    try:
        p.setJointMotorControl2(robot, 8, p.POSITION_CONTROL,
                               targetPosition=robot_arm_angles[0],
                               force=100)
        p.setJointMotorControl2(robot, 9, p.POSITION_CONTROL,
                               targetPosition=robot_arm_angles[1],
                               force=100)
        p.setJointMotorControl2(robot, 10, p.POSITION_CONTROL,
                               targetPosition=robot_gripper_angle,
                               force=100)
        p.setJointMotorControl2(robot, 11, p.POSITION_CONTROL,
                               targetPosition=robot_gripper_angle,
                               force=100)
    except:
        pass

    vx3 = 0
    vy3 = 0
    speed3 = 1

    if ord('a') in keys:
        vx3 = speed3

    if ord('d') in keys:
        vx3 = -speed3

    if ord('w') in keys:
        vy3 = speed3

    if ord('s') in keys:
        vy3 = -speed3

    p.resetBaseVelocity(robot2, linearVelocity=[vx3, vy3, 0])

    # Robot 2 arm controls - 'f' to extend, 'v' to retract
    if ord('f') in keys:
        robot2_arm_angles[0] = min(robot2_arm_angles[0] + arm_speed, arm_max_angle)
        robot2_arm_angles[1] = min(robot2_arm_angles[1] + arm_speed, arm_max_angle)

    if ord('v') in keys:
        robot2_arm_angles[0] = max(robot2_arm_angles[0] - arm_speed, arm_min_angle)
        robot2_arm_angles[1] = max(robot2_arm_angles[1] - arm_speed, arm_min_angle)

    # Robot 2 gripper controls - 'i' to open, 'k' to close
    if ord('i') in keys:
        robot2_gripper_angle = min(robot2_gripper_angle + gripper_speed, gripper_max_angle)

    if ord('k') in keys:
        robot2_gripper_angle = max(robot2_gripper_angle - gripper_speed, gripper_min_angle)

    # Control arm and gripper joints for robot 2
    try:
        p.setJointMotorControl2(robot2, 8, p.POSITION_CONTROL,
                               targetPosition=robot2_arm_angles[0],
                               force=100)
        p.setJointMotorControl2(robot2, 9, p.POSITION_CONTROL,
                               targetPosition=robot2_arm_angles[1],
                               force=100)
        p.setJointMotorControl2(robot2, 10, p.POSITION_CONTROL,
                               targetPosition=robot2_gripper_angle,
                               force=100)
        p.setJointMotorControl2(robot2, 11, p.POSITION_CONTROL,
                               targetPosition=robot2_gripper_angle,
                               force=100)
    except:
        pass