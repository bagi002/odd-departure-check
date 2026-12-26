# Builds and tests the ROS 2 packages in src/ with the dependencies of their package.xml files.
ARG ROS_DISTRO=humble
FROM ros:${ROS_DISTRO}

RUN apt-get update \
  && apt-get install -y --no-install-recommends python3-pytest python3-colcon-common-extensions \
  && rm -rf /var/lib/apt/lists/*

COPY src /tmp/src
RUN apt-get update \
  && rosdep update --rosdistro "$ROS_DISTRO" \
  && rosdep install --from-paths /tmp/src --ignore-src --default-yes --rosdistro "$ROS_DISTRO" \
  && rm -rf /var/lib/apt/lists/* /tmp/src

ENTRYPOINT ["/ros_entrypoint.sh"]
