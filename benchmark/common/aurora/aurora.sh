#!/usr/bin/env bash
# One command on Aurora over the connection the user opened, and never a login:  aurora.sh "remote command"
# Standard input goes through to the remote command. The flags are the reuse-only ones the project's Aurora
# instructions name (aurora-access.md): the user's own master socket only, no new connection (a dead-end proxy
# command), no prompt of any kind, one attempt. If the connection is gone this fails at once; it is the user's to open.
set -euo pipefail
[ $# = 1 ] && [ -n "$1" ] || { echo 'usage: aurora.sh "remote command"' >&2; exit 64; }
socket=/home/chia/.ssh/alcf-control/bastion.sock
folder=${socket%/*}
if [ -L "$folder" ] || [ ! -d "$folder" ] || [ "$(stat -c '%u:%a' -- "$folder")" != "$EUID:700" ] ||
   [ -L "$socket" ] || [ ! -S "$socket" ] || [ ! -O "$socket" ]; then
  echo 'aurora.sh: the connection the user opened is not there; no login attempted.' >&2
  exit 69
fi
command=${1//\'/\'\\\'\'}
inner="exec /usr/bin/ssh -T -o BatchMode=yes -o NumberOfPasswordPrompts=0"
inner+=" -o PreferredAuthentications=hostbased -o HostbasedAuthentication=yes"
inner+=" -o PasswordAuthentication=no -o KbdInteractiveAuthentication=no"
inner+=" -o PubkeyAuthentication=no -o GSSAPIAuthentication=no"
inner+=" -o StrictHostKeyChecking=yes -o ConnectionAttempts=1 -o ConnectTimeout=20"
inner+=" -o ControlMaster=no -o ControlPath=none -o ControlPersist=no"
inner+=" chian@aurora.alcf.anl.gov '$command'"
exec /usr/bin/ssh -F /home/chia/.ssh/config -S "$socket" -T \
  -o ControlMaster=no -o ControlPersist=no -o BatchMode=yes \
  -o ProxyCommand=/bin/false -o StrictHostKeyChecking=yes \
  -o ConnectionAttempts=1 -o ConnectTimeout=20 \
  -o PasswordAuthentication=no -o KbdInteractiveAuthentication=no \
  -o PubkeyAuthentication=no -o HostbasedAuthentication=no \
  -o GSSAPIAuthentication=no -o NumberOfPasswordPrompts=0 \
  alcf-bastion "$inner"
