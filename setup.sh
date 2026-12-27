#!/usr/bin/env bash
set -e

[ -f allow.yaml ] || cp allow.yaml.example allow.yaml
[ -f out-of-scope.yaml ] || cp out-of-scope.yaml.example out-of-scope.yaml
mkdir -p findings
echo "[+] Workspace initialized (allow.yaml, out-of-scope.yaml, findings/)"
