import React from 'react';
import ComponentCreator from '@docusaurus/ComponentCreator';

export default [
  {
    path: '/__docusaurus/debug',
    component: ComponentCreator('/__docusaurus/debug', 'e31'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/config',
    component: ComponentCreator('/__docusaurus/debug/config', '7af'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/content',
    component: ComponentCreator('/__docusaurus/debug/content', '916'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/globalData',
    component: ComponentCreator('/__docusaurus/debug/globalData', '622'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/metadata',
    component: ComponentCreator('/__docusaurus/debug/metadata', '75b'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/registry',
    component: ComponentCreator('/__docusaurus/debug/registry', '55e'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/routes',
    component: ComponentCreator('/__docusaurus/debug/routes', '567'),
    exact: true
  },
  {
    path: '/404',
    component: ComponentCreator('/404', '1b2'),
    exact: true
  },
  {
    path: '/',
    component: ComponentCreator('/', '137'),
    exact: true
  },
  {
    path: '/',
    component: ComponentCreator('/', 'c3b'),
    routes: [
      {
        path: '/',
        component: ComponentCreator('/', 'f0a'),
        routes: [
          {
            path: '/',
            component: ComponentCreator('/', '22f'),
            routes: [
              {
                path: '/intro',
                component: ComponentCreator('/intro', '283'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-1-ros2/nodes-topics-services',
                component: ComponentCreator('/module-1-ros2/nodes-topics-services', '0c3'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-1-ros2/rclpy-bridge',
                component: ComponentCreator('/module-1-ros2/rclpy-bridge', '0df'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-1-ros2/urdf-basics',
                component: ComponentCreator('/module-1-ros2/urdf-basics', '2db'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-2-simulation/gazebo-physics',
                component: ComponentCreator('/module-2-simulation/gazebo-physics', '56a'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-2-simulation/sensor-simulation',
                component: ComponentCreator('/module-2-simulation/sensor-simulation', 'a9a'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-2-simulation/unity-rendering',
                component: ComponentCreator('/module-2-simulation/unity-rendering', '08a'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-3-perception/isaac-sim',
                component: ComponentCreator('/module-3-perception/isaac-sim', 'e88'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-3-perception/nav2-movement',
                component: ComponentCreator('/module-3-perception/nav2-movement', 'e2b'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-3-perception/vslam-navigation',
                component: ComponentCreator('/module-3-perception/vslam-navigation', '4fd'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-4-vla/capstone-autonomous',
                component: ComponentCreator('/module-4-vla/capstone-autonomous', '225'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-4-vla/cognitive-planning',
                component: ComponentCreator('/module-4-vla/cognitive-planning', '622'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/module-4-vla/whisper-voice',
                component: ComponentCreator('/module-4-vla/whisper-voice', '9f6'),
                exact: true,
                sidebar: "tutorialSidebar"
              }
            ]
          }
        ]
      }
    ]
  },
  {
    path: '*',
    component: ComponentCreator('*'),
  },
];
