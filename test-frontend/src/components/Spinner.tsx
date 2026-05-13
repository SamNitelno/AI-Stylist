import React from 'react';
import styles from './Spinner.module.css';

interface SpinnerProps {
  size?: number;
}

const Spinner: React.FC<SpinnerProps> = ({ size = 120 }) => {
  return (
    <div className={styles.container} style={{ width: size, height: size }}>
      <svg className={styles.svg} viewBox="0 0 100 100">
        <circle
          className={styles.track}
          cx="50"
          cy="50"
          r="40"
          fill="none"
          strokeWidth="6"
        />
        <circle
          className={styles.indicator}
          cx="50"
          cy="50"
          r="40"
          fill="none"
          strokeWidth="6"
          strokeDasharray="180 251.2"
        />
      </svg>
    </div>
  );
};

export default Spinner;
