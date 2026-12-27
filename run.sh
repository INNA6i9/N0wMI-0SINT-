#!/usr/bin/env bash
set -e

if [ "$#" -eq 0 ]; then
  n0wmi info
  n0wmi --help
else
  n0wmi run "$*"
fi
