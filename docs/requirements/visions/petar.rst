Petar
=====

..
   Replace each "To be written" with your text. Lines indented under ".." like these are
   notes and do not appear on the page.

The project in my own words
---------------------------

..
   10 to 15 sentences. Which problem do we solve? What does our component do, and what does it
   not do? What is the hard part?

An Operational Design Domain (ODD) is a set of conditions under which an automated system is
designed to operate safely. Though this applies to all areas of automation it is especially important
in the automotive industry where safety and accountability are among the top priorities.
This project aims to deliver a ROS2 component for Autoware that can verify whether the
vehicle is in its ODD and, more importantly, predict if the vehicle is at risk of leaving its ODD
and signal it early enough to avoid such a case. The component doesn't have control over the vehicle.
It merely observes and signals when there is risk of ODD departure.

The hard part is accurately predicting when the vehicle is at risk of leaving its ODD. It requires
considering a large amount of variables and making an accurate prediction on how they will
interact with one another in a hard real-time setting while keeping false-positives low.

Who uses the result, and when
-----------------------------

..
   People and other software. In which situation do they need us?

- **The driver.** They are notified that they may need to take over soon, because the
  automated driving system is not designed for a situation outside its ODD. They need the
  warning early enough to react, and the reason for it.
- **A minimum risk manoeuvre module.** It is designed to bring the vehicle to a safe state
  when the automated driving system can no longer continue. It needs a signal that it can
  use without knowing how we computed it.

An example is mud, snow or debris that gradually blocks a camera. The automated driving system
loses sight of its surroundings, and somebody else has to act before it is blind.

Use cases
---------

..
   At least five, at least two about something going wrong. IDs: UC-PET-001, UC-PET-002, ...
   An example is on the page "Four views of the project".

.. uc:: The driver is warned before the route leaves the permitted area
   :id: UC-PET-001
   :actor: Driver

   **Situation:** the vehicle drives Route B. The route starts inside the geofence and its
   goal lies outside.

   **What happens:** the component compares the planned route with the geofence and sees where
   the vehicle will cross it.

   **Result:** the driver is told that a departure is expected, why, and roughly when. They
   take over before the boundary.

   **If it goes wrong:** without a route the component cannot look ahead along it. It says so,
   and still checks the current position.

.. uc:: A minimum risk manoeuvre starts while there is still time
   :id: UC-PET-002
   :actor: Minimum risk manoeuvre module

   **Situation:** light rain slowly gets heavier and approaches the limit of the ODD.

   **What happens:** the component follows the trend and reports a rising probability of
   departure while the rain is still allowed.

   **Result:** the module starts its manoeuvre before the limit is crossed. The component
   itself does not brake or steer.

   **If it goes wrong:** if the rain stops increasing, the probability falls again and the
   warning is withdrawn.

.. uc:: Mud gradually covers the camera
   :id: UC-PET-003
   :actor: Driver

   **Situation:** something goes wrong with a sensor: dirt covers more and more of the camera
   image.

   **What happens:** the component estimates the blocked part of the image and sees that it is
   growing towards the limit. It also stops trusting conditions that depend on this camera.

   **Result:** the driver is warned before the camera is too blocked to be used.

   **If it goes wrong:** if the camera is covered at once, there is no early warning. The
   component reports it as soon as it notices, and does not read an empty image as an empty
   road.

.. uc:: Data stops arriving or arrives late
   :id: UC-PET-004
   :actor: Minimum risk manoeuvre module

   **Situation:** something goes wrong inside the system: the list of detected objects stops,
   or arrives with a growing delay.

   **What happens:** the component notices that the data is too old to say anything about the
   traffic around the vehicle now.

   **Result:** it reports that the state cannot be determined and names the missing data. It
   does not keep reporting that the vehicle is inside.

   **If it goes wrong:** if the data returns only briefly, the component waits until it is
   steady before it trusts it again.

.. uc:: A cyclist appears without notice
   :id: UC-PET-005
   :actor: Driver

   **Situation:** a cyclist comes out from behind a parked truck, already well within the
   distance in which the ODD allows none.

   **What happens:** nothing pointed to it, so the departure could not be predicted.

   **Result:** the component reports at once that the vehicle is outside its ODD, and why.

   **If it goes wrong:** if the detection flickers, the report does not flicker with it.

.. uc:: Traffic stays just below the limit
   :id: UC-PET-006
   :actor: Driver

   **Situation:** the number of vehicles nearby goes up and down, but never exceeds what the
   ODD allows.

   **What happens:** the component sees that the limit is close, but that there is no steady
   trend towards it.

   **Result:** the driver is not asked to take over, or is warned once and not again and
   again. They keep trusting the warnings.

   **If it goes wrong:** if the limit is crossed after all, the component reports it at once.

What could go wrong
-------------------

..
   Data that is missing, late, wrong or extreme. What should the component do then?

- **Missing data.** A sensor or another module stops sending. The component reports *cannot be
  determined* and names what is missing. It never assumes that the vehicle is inside.
- **Periodic latency in data.** The values are correct but describe the past. The component
  checks the age of each value and stops using it when it is too old.
- **Sudden extremes in data.** A jump can be a measurement error or a real, sudden departure.
  The component should not ignore it. It should mark the value as doubtful and check whether
  the next values confirm it.
- **Unexpected jitter in data.** Values that jump around a limit must not make the report
  switch back and forth, and an irregular rate must not look like a trend.

How I would know that it works
------------------------------

..
   What would you measure, what would you compare it with, and which result would convince you?

I would run scripted scenarios in which I know by construction if and when the vehicle leaves
its ODD:

- Leaving the mapped or permitted area, speed or road-type limits, degraded visibility or
  sensor performance, degraded localization.
- Gradual and sudden departures.
- Cases that come close to a limit without crossing it, and scenarios without any departure.
- Injected measurement faults, and repeated runs.

I would measure how many departures were detected, how long before the departure the warning
came, and how many warnings were false. I would compare the results with our own reference of
when the vehicle was really inside or outside, and with a simple check of the current values
against fixed limits.

Passing a test suite that covers all use cases would convince me that it works. To convince me
that the prediction is worth it, it must also warn earlier than the simple check on gradual
departures, without so many false alarms that a driver would ignore it.

Open questions
--------------

..
   What is unclear? What would you leave out? What do you assume without being sure?

**Unclear**

- How early is early enough? A driver and a minimum risk manoeuvre module probably need
  different lead times.
- How many false alarms are acceptable in return for an earlier warning?
- What do we report if one condition is clearly violated and another one is unknown? I would
  say *outside*, because one violation is enough.
- The ODD limits camera occlusion, but says nothing about a blocked lidar or radar, or about
  poor localization. Are these departures, or do they only lead to *cannot be determined*?
- How do we tell a sudden extreme that is real from a measurement error, without losing time?

**What I would leave out**

- Predicting events that nothing on board points to, such as a cyclist behind a truck. There I
  would only expect fast detection.
- Deciding what the driver or the vehicle should do after the warning.

**What I assume without being sure**

- There is a driver in the vehicle who can take over. The ODD only says that there is no
  remote operator.
- The component has to work in hard real time. The brief only asks us to measure its
  computation cost.
- The planned route is available and does not change often, so we can look ahead along it.
