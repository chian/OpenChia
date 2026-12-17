# Read with `.` on an Aurora compute node by every job, before anything else: the repository, unpacked once on the
# node's memory disk from the tarball CODE names under $W/code; the tools; the container engine with its files on that
# disk; the folder names. Nothing of the repository is on a node before this, so a job reads this file out of the
# tarball itself:
#   . <(tar -xzOf /lus/flare/projects/BioReason-Aurora-Test/chian/gpal-bench/code/$CODE ./benchmark/common/aurora/node_setup.sh)
#   [ -d "${REPO:-}/benchmark" ] || exit 1
# The tarball is made on the workstation from the repository's folder with `tar -czf FILE -C REPOSITORY .`, leaving out
# runs/, tests/, docs/, .git/ and what is only this machine's (the line is in benchmark/mle_bench/README.md). It sets W, R, T, P, REPO, COMMON and INSIDE, and leaves `say` and `podman` usable.
# A script of the unpacked repository reads it again from there, as a process of its own, and gets the same.
W=/lus/flare/projects/BioReason-Aurora-Test/chian/gpal-bench
R=/tmp/$USER-run
T=$W/tools
P=http://proxy.alcf.anl.gov:3128
mkdir -p "$R/tmp" "$R/tools-bin"
# Read out of the tarball, this unpacks it once on the node, in a folder named by the tarball: every problem a job runs
# there runs the same code, and a script that is running is never written over. Read from a file, it is the repository
# that file is in.
if [ -f "${BASH_SOURCE[0]}" ]; then
  REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)
else
  REPO=$R/code/${CODE:?CODE names the tarball of the code}; REPO=${REPO%.tgz}
  if [ ! -e "$REPO/.whole" ]; then
    rm -rf "$REPO" && mkdir -p "$REPO" && tar -xzf "$W/code/$CODE" -C "$REPO" && touch "$REPO/.whole"
  fi
fi
COMMON=$REPO/benchmark/common
# Where a room shows the repository: its path on the workstation, where its .venv was built and which the .venv names.
INSIDE=/home/chia/repos/OpenChia
began=${began:-$(date +%s)}
say() { echo; echo "##### $(date -u +%H:%M:%S) (+$(( $(date +%s) - began ))s) $*"; }
export http_proxy=$P https_proxy=$P HTTP_PROXY=$P HTTPS_PROXY=$P no_proxy=localhost,127.0.0.1
cp -n "$T"/bin/* "$R/tools-bin/" 2> /dev/null
module load podman > /dev/null 2>&1
export PATH=$R/tools-bin:$PATH
export XDG_RUNTIME_DIR=/tmp/$USER-run-rt; mkdir -p "$XDG_RUNTIME_DIR"; chmod 700 "$XDG_RUNTIME_DIR"
export CONTAINERS_STORAGE_CONF=$R/storage.conf
[ -s "$CONTAINERS_STORAGE_CONF" ] || printf '[storage]\ndriver = "overlay"\ngraphroot = "%s/containers/root"\nrunroot = "%s/containers/run"\n' "$R" "$R" > "$CONTAINERS_STORAGE_CONF"
[ -d "$REPO/benchmark" ]
