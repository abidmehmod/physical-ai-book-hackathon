import React from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import styles from './HomepageFeatures.module.css';

const FeatureList = [
  {
    title: 'Complete Robotics Pipeline',
    description: (
      <>
        Learn the end-to-end robotics pipeline from ROS 2 fundamentals to Vision-Language-Action systems.
      </>
    ),
  },
  {
    title: 'Integrated RAG Chatbot',
    description: (
      <>
        Access an embedded RAG chatbot that answers questions based on book content with source grounding.
      </>
    ),
  },
  {
    title: 'Humanoid Robotics Focus',
    description: (
      <>
        Specialized content focusing on humanoid robots, from simulation to real-world deployment.
      </>
    ),
  },
];

function Feature({title, description}) {
  return (
    <div className={clsx('col col--4')}>
      <div className="text--center padding-horiz--md">
        <h3>{title}</h3>
        <p>{description}</p>
      </div>
    </div>
  );
}

export default function HomepageFeatures() {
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