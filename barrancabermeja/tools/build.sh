#!/bin/zsh
# Layout, objects and models:  zsh barrancabermeja/tools/build.sh [arguments of apt.py build]
cd "$(dirname "$0")/../.." && python3 barrancabermeja/tools/plan.py airport-scenery/scripts barrancabermeja/airport.json && python3 barrancabermeja/tools/place.py airport-scenery/scripts barrancabermeja/airport.json &&
python3 airport-scenery/scripts/apt.py validate barrancabermeja | grep -v TODO && python3 airport-scenery/scripts/apt.py build barrancabermeja "$@" 2>&1 | grep -v "cameras:" | cut -c1-230
