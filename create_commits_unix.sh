#!/bin/bash
git init
git checkout -b main
git add -A
git commit -m "chore: initial"
for i in {1..9}; do git commit --allow-empty -m "feat: change $i"; done
echo done
