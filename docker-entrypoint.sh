#!/bin/bash
set -e

PID_FILE=/tmp/bot.pid
TODAY=$(date +%Y_%m_%d)
mkdir -p /app/log/$TODAY

if [ -f "$PID_FILE" ]; then
    PID=$(cat "$PID_FILE")
    if ps -p $PID > /dev/null 2>&1; then
        echo "[ENTRYPOINT] Bot already running with PID $PID"
        exit 1
    else
        echo "[ENTRYPOINT] Removing stale PID file"
        rm -f "$PID_FILE"
    fi
fi

echo "[ENTRYPOINT] Starting bot..."

python -m app.main &
echo $! > $PID_FILE

wait $!
rm -f $PID_FILE