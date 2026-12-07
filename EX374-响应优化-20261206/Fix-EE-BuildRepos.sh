#!/bin/bash
# EX374 本地环境修复：给 EE 基础镜像打"内网源补丁"，使原版 ansible-builder build 在隔离网可用。
# 在 workstation 上以 student 运行。workstation 被 reset 后需重跑（约 2 分钟）。
# 回滚：podman tag ee-29-rhel8:orig ee-29-rhel8:latest 等。
set -e
cd /home/student
mkdir -p ee-patch && cd ee-patch
cp -f /etc/yum.repos.d/rhel-dvd.repo /etc/yum.repos.d/additional.repo .

podman tag hub.lab.example.com/ee-29-rhel8:latest ee-29-rhel8:orig
podman tag hub.lab.example.com/ansible-builder-rhel8:latest ansible-builder-rhel8:orig

printf 'FROM ee-29-rhel8:orig\nUSER root\nRUN rm -f /etc/yum.repos.d/*.repo\nCOPY rhel-dvd.repo additional.repo /etc/yum.repos.d/\n' > Containerfile.ee29
podman build -q -f Containerfile.ee29 -t ee-29-rhel8:latest -t hub.lab.example.com/ee-29-rhel8:latest .

printf 'FROM ansible-builder-rhel8:orig\nUSER root\nRUN rm -f /etc/yum.repos.d/*.repo\nCOPY rhel-dvd.repo additional.repo /etc/yum.repos.d/\n' > Containerfile.builder
podman build -q -f Containerfile.builder -t ansible-builder-rhel8:latest -t hub.lab.example.com/ansible-builder-rhel8:latest .

echo "=== patched ee-29 repo files:"
podman run --rm ee-29-rhel8:latest ls /etc/yum.repos.d/
echo "=== baseurl:"
grep -h baseurl rhel-dvd.repo additional.repo || true
echo "=== repomd reachability from container:"
URL=$(grep -h baseurl rhel-dvd.repo | head -1 | cut -d= -f2 | tr -d ' ')
podman run --rm ee-29-rhel8:latest bash -c "curl -sk -o /dev/null -w '%{http_code}\n' --max-time 10 $URL/repodata/repomd.xml" || true
echo "EE-REPO-PATCH-DONE"
