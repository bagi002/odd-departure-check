# Source code

Empty on purpose: requirements and architecture come first. This is a **proposal** for the
layout. The architecture decides the real one.

```text
src/
├── odd_monitor/               the runtime monitor, a ROS 2 package
│   ├── package.xml
│   ├── config/                parameters: thresholds, horizon, topic names
│   ├── launch/                starts the monitor with one command
│   ├── odd_monitor/
│   │   ├── conditions/        one check for each ODD condition
│   │   ├── estimators/        attributes without a ready signal, such as visibility
│   │   ├── prediction/        departure probability over the horizon
│   │   ├── state_machine.py   four states with hysteresis
│   │   └── node.py            the only file that knows ROS
│   └── test/{unit,integration}/
├── odd_monitor_msgs/          messages, only if Autoware has no suitable type
├── odd_scenarios/             scenarios on Route A and B, injected conditions and faults
│   └── test/qa/
└── odd_evaluation/            offline: reference labels, baselines, metrics, plots
    └── test/unit/
```

Why these boundaries:

- **The monitor cannot see the truth.** Injected conditions live in `odd_scenarios` and
  reference labels in `odd_evaluation`, and `odd_monitor` depends on neither.
- **The logic is testable without ROS.** Only `node.py` touches topics, so unit tests are fast.
- **The evaluation is separate.** It runs again on any recording and produces the numbers in the
  report.

The pipelines find packages by their `package.xml` and tests in `test/unit`,
`test/integration` and `test/qa`. They run the tests with pytest. If the team chooses C++,
`infrastructure/ci/run_tests.sh` has to learn to run gtest too.
