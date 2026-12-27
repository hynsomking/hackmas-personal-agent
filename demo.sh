#!/bin/bash
# Demo: run the agent inside the hackmas-agent Sprite (GitHub connector, prefix hackmas-*).
set -x
fly sprites list -o hynsom-king
fly sprites use hackmas-agent
cat agent.py | fly sprites exec --stdin -- bash -c 'cat > agent.py && python3 agent.py && echo ---REPORT--- && ls -l report.md && hostname'
fly sprites usage hackmas-agent || fly sprites usage
