FROM ros:lyrical-ros-base

ENV DEBIAN_FRONTEND=noninteractive \
    ROS_DOMAIN_ID=33 \
    ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST \
    PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-pip python3-venv iputils-ping procps nano \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /demo
# No Webots installation inside Docker: Webots runs on the host.
# No ROS-to-host DDS required: ROS nodes talk inside the container only.
CMD ["bash"]
