#!/bin/bash
exec ssh -F /home/hatch/workspace/android-dev-saopaulo/ssh-config android-dev "$@"
