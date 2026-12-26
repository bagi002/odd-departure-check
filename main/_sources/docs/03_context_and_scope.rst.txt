3. Context and scope
====================

What the assignment fixes about the surroundings of the monitor. Nodes and topics follow once
the interfaces are designed.

.. mermaid::
   :alt: Autoware feeds the ODD monitor, which signals to a consumer. Evaluation tooling compares the signal with reference labels the monitor never sees.

   flowchart LR
     odd["ODD description<br/>odd.json"] --> monitor
     map["Lanelet2 map<br/>and route"] --> monitor
     autoware["Autoware<br/>vehicle and sensor data"] --> monitor
     monitor["ODD monitor"] -- "state and probability" --> consumer["Consumer, for example<br/>a minimum risk manoeuvre"]
     monitor -- "recorded signal" --> evaluation["Evaluation tooling<br/>offline"]
     labels["Reference labels"] --> evaluation

There is no arrow from the reference labels to the monitor, and none from injected conditions:
the monitor sees only what a real vehicle would see (:need:`PB-OWN-01`,
:need:`PB-OWN-02`).

.. admonition:: To be written

   - Which Autoware components the monitor reads from and who reads its signal.
   - Every external interface: topic, message type, direction, rate, QoS, frame, units.
   - What is outside the scope.
