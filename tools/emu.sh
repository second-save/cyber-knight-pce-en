#!/bin/sh
# tools/emu.sh ROM SCENARIO.lua SNAPDIR: run MAME headless with the Lua harness (tools/emu.lua); snapshots go to SNAPDIR
rm -rf "$3"
CK_SCRIPT=$2 mame pce -cart "$1" -video none ${WAV:--sound none} -nothrottle -snapshot_directory "$3" -snapname 'f%i' -state_directory sta -autoboot_script tools/emu.lua -skip_gameinfo 2>&1 | grep -v -E "Warning|Average"
true
