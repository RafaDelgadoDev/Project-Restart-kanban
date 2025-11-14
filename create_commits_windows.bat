@echo off
git init
git checkout -b main
git add -A
git commit -m "chore: initial"
for /L %%i in (1,1,9) do git commit --allow-empty -m "feat: change %%i"
echo done
