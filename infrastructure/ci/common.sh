# Shared by all pipeline scripts: source it, do not run it.
# shellcheck shell=bash disable=SC2034
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
BUILD="$ROOT/build"
cd "$ROOT"

# Use the local environment made by "make setup" if there is one.
if [[ -z "${CI:-}" && -d "$ROOT/.venv" ]]; then
  export PATH="$ROOT/.venv/bin:$PATH"
fi

# ROS 2 distribution of the container that builds and tests src/.
ROS_DISTRO="${ROS_DISTRO:-humble}"
ROS_IMAGE="odd-departure-check:$ROS_DISTRO"

section() { printf '\n== %s ==\n' "$*"; }

has_packages() { [[ -n "$(find src -name package.xml -print -quit)" ]]; }

build_image() {
  docker build --quiet --build-arg ROS_DISTRO="$ROS_DISTRO" \
    --file infrastructure/docker/Dockerfile --tag "$ROS_IMAGE" . >/dev/null
}

# Run a command in the ROS 2 container, on the repository, as the current user.
in_ros() {
  docker run --rm --user "$(id -u):$(id -g)" --env HOME=/tmp \
    --volume "$ROOT:/ws" --workdir /ws "$ROS_IMAGE" bash -c "$1"
}

build_ros() {
  build_image
  in_ros "colcon --log-base build/ros/log build --base-paths src \
    --build-base build/ros/build --install-base build/ros/install"
}
