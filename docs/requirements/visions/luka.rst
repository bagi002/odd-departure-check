Luka
====

..
   Replace each "To be written" with your text. Lines indented under ".." like these are
   notes and do not appear on the page.

The project in my own words
---------------------------

..
   10 to 15 sentences. Which problem do we solve? What does our component do, and what does it
   not do? What is the hard part?

An automated vehicle may drive by itself only under the conditions it was designed for, its ODD.
We build a ROS 2 component for Autoware that recognises whether the vehicle is inside its ODD.
From the data collected so far, the map and the route, it also predicts whether the vehicle is
about to leave the ODD, and with which probability. The component supervises the vehicle and its
surroundings and signals what it finds. It does not steer, brake or stop the vehicle: other
modules or the driver react to the signal.

We do not change the given ODD. We check for each of its 21 conditions whether it can be
monitored on board, and document the ones that cannot. For each condition we find out where its
value comes from (a sensor, the map, an estimate or nowhere), how accurate it is and how late it
arrives. The simulator does not provide every condition, for example visibility, road surface or
sensor performance. For the tests we therefore script such values or degrade sensor data on
purpose. The monitor must not know that a value was injected: it sees only what a real vehicle
would see.

The hardest part is the early prediction. The probability should be as accurate as possible, and
the number of false alarms low, although the measured data is not accurate enough to be
certain.

Who uses the result, and when
-----------------------------

..
   People and other software. In which situation do they need us?

- **The driver.** Automated driving is safe only while its limits are clearly known. When a limit
  comes closer, the driver has to learn early that they must take over.
- **A module that triggers a minimum risk manoeuvre.** If nobody takes over, it needs a clear
  signal to bring the vehicle to a safe state.
- **A planning module.** With an early and probable warning it can change the further driving, and
  perhaps avoid the departure. The decision is made there, not in our component.

A typical situation is a low sun that blinds the camera. The system cannot rely on its perception
any more, and somebody has to know this before it happens.

Use cases
---------

..
   At least five, at least two about something going wrong. IDs: UC-LUK-001, UC-LUK-002, ...
   An example is on the page "Four views of the project".

.. uc:: The driver takes over before the automated part of the route ends
   :id: UC-LUK-001
   :actor: Driver

   **Situation:** only a part of the route is inside the ODD, as with a truck that drives itself
   on the motorway and is driven by a person in the city. On Route B, the road after the right
   turn has a speed limit of 60 km/h, and the ODD allows 50 km/h.

   **What happens:** the monitor compares the route ahead with the rules for the road and sees
   where the permitted part ends.

   **Result:** the driver gets the warning before that place and has time to take over.

   **If it goes wrong:** without a route the monitor cannot look ahead. It says so, and still
   checks the current road.

.. uc:: The vehicle approaches the edge of the permitted area
   :id: UC-LUK-002
   :actor: Minimum risk manoeuvre module

   **Situation:** the vehicle may drive by itself only in a precisely defined area with known
   intersections and traffic lights. A working machine in a fenced field is a similar case: on the
   public road a person drives it.

   **What happens:** the monitor follows the position of the vehicle and its route towards the
   edge of the geofence.

   **Result:** the module learns that the vehicle is about to leave the area, with a probability,
   and that the geofence is the reason.

   **If it goes wrong:** if the position is not accurate enough to tell the side of the edge, the
   monitor reports *cannot be determined*.

.. uc:: Pedestrians and cyclists appear around the vehicle
   :id: UC-LUK-003
   :actor: Driver

   **Situation:** the system is designed for a road with few pedestrians and no cyclists. More
   pedestrians gather near the vehicle, or a cyclist comes closer.

   **What happens:** the monitor counts them in the zones that the ODD defines and follows how the
   situation develops.

   **Result:** the driver is warned when the limit is about to be crossed, and informed when it is
   crossed.

   **If it goes wrong:** a cyclist who appears suddenly leaves no time for a warning. The monitor
   then reports *outside* at once.

.. uc:: The low sun is about to blind the camera
   :id: UC-LUK-004
   :actor: Driver

   **Situation:** the sun is low, and the route turns towards it.

   **What happens:** the monitor compares the position of the sun with the heading of the vehicle
   along the route, and observes how much of the camera image is blocked.

   **Result:** the driver is warned before the glare begins and can take over.

   **If it goes wrong:** if the state of the camera is unknown, the monitor does not assume that
   the camera sees well.

.. uc:: A planning module uses the early warning to avoid the departure
   :id: UC-LUK-005
   :actor: Planning module

   **Situation:** the vehicle is still inside the ODD, but its planned way leads out of it.

   **What happens:** the monitor publishes the probability of the departure and its reason.

   **Result:** the planning module can choose another way or a lower speed, if one of them helps.
   The monitor only informs.

   **If it goes wrong:** a false alarm causes an unnecessary change of the drive. This is why the
   module needs the probability and not only a yes or no.

.. uc:: The vehicle is wrong about where it is
   :id: UC-LUK-006
   :actor: Minimum risk manoeuvre module

   **Situation:** something goes wrong. The localization drifts and the vehicle drives in the wrong
   place, but the system believes that everything is fine.

   **What happens:** the monitor checks how certain the position is, and does not only use its
   value.

   **Result:** it reports *cannot be determined* when the position is too uncertain to check the
   conditions that depend on it.

   **If it goes wrong:** the localization is wrong and claims to be certain. We test how long the
   monitor stays reliable in this case.

.. uc:: A sensor suddenly delivers a wrong or extreme value
   :id: UC-LUK-007
   :actor: Driver

   **Situation:** something goes wrong. The light changes abruptly, or a reflection on a wet road
   blinds the camera, and a value jumps.

   **What happens:** the monitor checks whether the value is possible and, where there is a second
   source, whether that source confirms it.

   **Result:** a single wrong value does not cause a false alarm. A real sudden change is still
   reported.

   **If it goes wrong:** if extreme values pile up, the monitor stops trusting the sensor and
   reports *cannot be determined*.

.. uc:: A value stops arriving during the drive
   :id: UC-LUK-008
   :actor: Minimum risk manoeuvre module

   **Situation:** something goes wrong. A sensor or a module stops sending, and the last value gets
   older.

   **What happens:** the monitor waits for a time that was defined in advance.

   **Result:** then it reports *cannot be determined* and names the missing value. The module can
   start a handover or stop the vehicle.

   **If it goes wrong:** if another condition is already known to be violated, the answer stays
   *outside*, although one value is missing.

What could go wrong
-------------------

..
   Data that is missing, late, wrong or extreme. What should the component do then?

- **There is no ready signal in Autoware.** We estimate the value from other data on board. If this
  is impossible, we document the gap. We inject such conditions only in the tests, and never as a
  replacement for a missing value in the monitor.
- **A value is missing or late.** After a defined time the monitor reports *cannot be determined*.
  This is not the same as *outside*: we do not know that the vehicle left the ODD, but nobody
  should rely on it being inside.
- **A value is wrong.** Each value comes with a measure of how much we trust it and an accepted
  error. Close to a limit, this error decides how certain the answer can be.
- **A value is extreme.** Each input has a range of valid values. A single value outside it is not
  used, but it is recorded. Where several sensors observe the same thing, we compare them to find
  out whether the extreme is real. Too many extremes in a short time mean that the sensor is not
  reliable, and the monitor reports it.

How I would know that it works
------------------------------

..
   What would you measure, what would you compare it with, and which result would convince you?

I would test many different situations on Route A and Route B, inside the limits of the
assignment: gradual and sudden departures, cases close to a limit, drives without a departure, and
faulty data. The early warning needs the most attention.

**What I would compare.** The answer of the monitor with our own reference, built from the values we
injected, the true state in the simulator and the map. The monitor never sees this reference. A
value that the monitor itself reads from Autoware is not a reference, because both would contain
the same error. I would also compare the monitor with a simple one that only checks current values
against fixed limits. This shows what the prediction adds.

**What I would measure.** How many departures are detected and how many are missed, how early the
warning comes, how many alarms are false, and whether the probability matches what really happens.

**What would convince me.**

- The false alarms stay below a limit that we set before the experiments.
- The monitor tells with a high, measured reliability whether the vehicle is inside, about to
  leave or outside.
- Each of the 21 conditions is either monitored, with a known error, or documented as a gap.
- The warning comes earlier than from the simple monitor, and we can show what this costs in false
  alarms.

Open questions
--------------

..
   What is unclear? What would you leave out? What do you assume without being sure?

**Unclear**

- After how much time without a value do we report *cannot be determined*? How much delay is
  acceptable for each sensor?
- How many extreme values are too many, and how do we tell a real extreme from a fault?
- How much do we trust each measured value?
- Can we predict that a value will change, gradually or suddenly, and can we know why it changes?
- Does Autoware already react when the vehicle leaves the ODD, for example by stopping, or does
  another module have to use our signal for that?

**What I would leave out**

- Stopping or steering the vehicle after a departure. We provide the signal for it.
- Vehicles and places outside the given ODD, such as motorways, garages and fields. They only show
  where the same idea is useful.

**What I assume**

- Conditions that the simulator does not provide can be injected realistically enough.
- While the vehicle is inside the ODD, Autoware drives the given route by itself.
