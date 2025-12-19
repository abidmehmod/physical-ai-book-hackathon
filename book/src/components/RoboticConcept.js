import React from 'react';
import clsx from 'clsx';
import styles from './RoboticConcept.module.css';

const FeatureList = [
  {
    title: 'ROS 2 Fundamentals',
    description: (
      <>
        Learn the core concepts of Robot Operating System 2, including nodes, topics, services,
        and the rclpy Python client library for agent integration.
      </>
    ),
  },
  {
    title: 'Simulation & Digital Twins',
    description: (
      <>
        Explore Gazebo physics simulation, sensor modeling, and Unity-based high-fidelity
        rendering for digital twin applications.
      </>
    ),
  },
  {
    title: 'AI & Perception',
    description: (
      <>
        Understand perception systems, VSLAM navigation, and NVIDIA Isaac pipelines
        for intelligent robot behavior.
      </>
    ),
  },
];

function Feature({Svg, title, description}) {
  return (
    <div className={clsx('col col--4')}>
      <div className="text--center">
        {/* Add a robot-themed SVG or icon here */}
      </div>
      <div className="text--center padding-horiz--md">
        <h3>{title}</h3>
        <p>{description}</p>
      </div>
    </div>
  );
}

export default function RoboticConcepts() {
  return (
    <section className={styles.features}>
      <div className="container">
        <div className="row">
          {FeatureList.map((props, idx) => (
            <Feature key={idx} {...props} />
          ))}
        </div>
      </div>
    </section>
  );
}