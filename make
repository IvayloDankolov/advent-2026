#!/bin/bash

DAY="$1"

if [ -z "$DAY" ] || ! [[ "$DAY" =~ ^[0-9]+$ ]]; then
  echo "Just type a number"
  exit 1
fi

LOC="day$DAY"

if [ -d "$LOC" ]; then
  echo "Day $DAY already exists"
  exit 1
fi

mkdir -p $LOC
touch $LOC/a.py
touch $LOC/b.py
touch $LOC/example.in
touch $LOC/personal.in
echo "# Day $DAY" > $LOC/notes.md