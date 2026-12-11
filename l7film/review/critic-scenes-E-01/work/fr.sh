#!/bin/bash
# fr.sh <video> <t> <out.png> [crop]
v=$1; t=$2; o=$3; c=$4
if [ -n "$c" ]; then ffmpeg -hide_banner -loglevel error -y -ss $t -i $v -frames:v 1 -vf crop=$c $o; else ffmpeg -hide_banner -loglevel error -y -ss $t -i $v -frames:v 1 $o; fi
