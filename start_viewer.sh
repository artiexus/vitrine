#!/bin/sh
# macOS / Linux: starts a small local web server for the viewer and opens it.
cd "$(dirname "$0")"
PORT=8765
URL="http://localhost:$PORT/viewer.html"
( sleep 1; (command -v open >/dev/null && open "$URL") || xdg-open "$URL" ) >/dev/null 2>&1 &
exec python3 -m http.server "$PORT" --bind 127.0.0.1
