/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  tutorialSidebar: [
    'intro',
    {
      type: 'category',
      label: 'Module 1 - ROS 2: The Robotic Nervous System',
      items: [
        'module-1-ros2/nodes-topics-services',
        'module-1-ros2/rclpy-bridge',
        'module-1-ros2/urdf-basics',
      ],
    },
    {
      type: 'category',
      label: 'Module 2 - Digital Twin (Gazebo & Unity)',
      items: [
        'module-2-simulation/gazebo-physics',
        'module-2-simulation/sensor-simulation',
        'module-2-simulation/unity-rendering',
      ],
    },
    {
      type: 'category',
      label: 'Module 3 - AI-Robot Brain (NVIDIA Isaac™)',
      items: [
        'module-3-perception/isaac-sim',
        'module-3-perception/vslam-navigation',
        'module-3-perception/nav2-movement',
      ],
    },
    {
      type: 'category',
      label: 'Module 4 - Vision-Language-Action (VLA)',
      items: [
        'module-4-vla/whisper-voice',
        'module-4-vla/cognitive-planning',
        'module-4-vla/capstone-autonomous',
      ],
    },
  ],
};

module.exports = sidebars;