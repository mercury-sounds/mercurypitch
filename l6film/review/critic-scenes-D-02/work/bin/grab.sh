#!/bin/bash
# grab.sh clip t out.png  (accurate seek)
ffmpeg -v error -y -i "$1" -ss "$2" -frames:v 1 "$3"
