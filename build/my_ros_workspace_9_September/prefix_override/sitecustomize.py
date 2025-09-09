import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/admin-8/batch-1/ros2_ws/install/my_ros_workspace_9_September'
