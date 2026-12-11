#!/bin/bash
# Open a walkthrough on the Android emulator:  bash tools/walkthrough/open.sh <project> <flow>
# Serves the repo on localhost:8765, boots the emulator if it isn't running, and opens the flow in Chrome.
# WALKTHROUGH_AVD picks the emulator (default: the first one `emulator -list-avds` prints).
set -e
PROJECT=$1; FLOW=$2
[ -z "$FLOW" ] && { echo "usage: open.sh <project> <flow>"; exit 1; }
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../.." && pwd)
[ -f "$ROOT/projects/$PROJECT/walkthrough/$FLOW/index.html" ] || { echo "Not built yet: run walkthrough.py build $PROJECT $FLOW"; exit 1; }
SDK=${ANDROID_HOME:-$HOME/Library/Android/sdk}; ADB=$SDK/platform-tools/adb; PORT=${WALKTHROUGH_PORT:-8765}   # WALKTHROUGH_PORT when 8765 is busy
LOGS=${TMPDIR:-/tmp}

if ! curl -s -o /dev/null "http://127.0.0.1:$PORT/"; then
  nohup python3 "$HERE/serve.py" $PORT > "$LOGS/walkthrough-serve.log" 2>&1 &
  sleep 1
fi
if ! "$ADB" devices | grep -q "^emulator-"; then
  AVD=${WALKTHROUGH_AVD:-$("$SDK/emulator/emulator" -list-avds | head -1)}
  echo "Booting $AVD…"
  # the Mac's webcam as the phone's front camera, so a flow with "camera" shows the person holding it
  nohup "$SDK/emulator/emulator" -avd "$AVD" -no-snapshot-save -no-boot-anim -camera-front webcam0 > "$LOGS/walkthrough-emulator.log" 2>&1 &
fi
"$ADB" wait-for-device
until [ "$("$ADB" shell getprop sys.boot_completed | tr -d '\r')" = "1" ]; do sleep 2; done
"$ADB" reverse tcp:$PORT tcp:$PORT > /dev/null
URL="http://localhost:$PORT/projects/$PROJECT/walkthrough/$FLOW/index.html?v=$(date +%s)"   # a new load every time, never a hash jump in the old page
# one app id: Chrome reuses the same tab on every open instead of stacking new ones
"$ADB" shell am start -a android.intent.action.VIEW -d "$URL" --es com.android.browser.application_id walkthrough com.android.chrome > /dev/null
echo "Open on the emulator: $URL"
