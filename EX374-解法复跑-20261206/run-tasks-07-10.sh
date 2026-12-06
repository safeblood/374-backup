#!/bin/bash
set -euo pipefail
set -x
START=$(date +%s)
printf 'RERUN_TASKS_7_10_START=%s\n' "$(date --iso-8601=seconds)"

printf '\n===== TASK 7: install certified collection =====\n'
cd /home/student
mkdir -p /home/student/mycollections
archive=/tmp/redhat-rhel_system_roles-1.20.0.tar.gz
test -s "$archive"
printf '%s  %s\n' 'ded72bcd98dff168ddc53d362cd48d1ef41361c40d1bfecf93d14d7623a570b0' "$archive" | sha256sum -c -
/usr/bin/time -f 'TASK7_INSTALL_ELAPSED=%E' ansible-galaxy collection install -p /home/student/mycollections "$archive" --force
ansible-galaxy collection list -p /home/student/mycollections | grep -E 'redhat\.rhel_system_roles[[:space:]]+1\.20\.0'
python3 -c 'import json; p="/home/student/mycollections/ansible_collections/redhat/rhel_system_roles/MANIFEST.json"; d=json.load(open(p)); assert d["collection_info"]["version"] == "1.20.0"; print("TASK7_MANIFEST_VERSION=1.20.0")'
rm -f "$archive"

printf '\n===== TASK 8: build custom collection; existing published object retained =====\n'
cd /home/student/custom_collection/rhel/user
sha256sum roles/newuser/tasks/main.yml /home/student/custom_collection/tasks_main.yml
sha256sum roles/newuser/files/users.conf /home/student/custom_collection/users.conf
/usr/bin/time -f 'TASK8_BUILD_ELAPSED=%E' ansible-galaxy collection build --force
test -s rhel-user-1.0.0.tar.gz
tar -tzf rhel-user-1.0.0.tar.gz | grep -E '(roles/newuser/(tasks/main.yml|files/users.conf)|meta/runtime.yml)$'
printf 'TASK8_REBUILT_EXISTING_PUBLISHED_COLLECTION_NOT_REUPLOADED\n'

printf '\n===== TASK 9: rebuild and verify ee-user-supported:2.2 =====\n'
podman tag hub.lab.example.com/ee-29-rhel8:latest ee-29-rhel8:latest
podman tag hub.lab.example.com/ansible-builder-rhel8:latest ansible-builder-rhel8:latest
cd /home/student/b1
grep -E '^(version: 1|  EE_BASE_IMAGE: ee-29-rhel8:latest|  EE_BUILDER_IMAGE: ansible-builder-rhel8:latest)$' execution-environment.yml
grep -F -- '- name: /build/rhel-user-1.0.0.tar.gz' requirements.yml
ansible-builder create
cp /etc/yum.repos.d/rhel-dvd.repo /etc/yum.repos.d/additional.repo context/
cp /home/student/custom_collection/rhel/user/rhel-user-1.0.0.tar.gz context/_build/
awk 'BEGIN{inserted=0} /^FROM /{print; print "USER root"; print "RUN rm -f /etc/yum.repos.d/*.repo"; print "COPY rhel-dvd.repo /etc/yum.repos.d/rhel-dvd.repo"; print "COPY additional.repo /etc/yum.repos.d/additional.repo"; inserted=1; next} /^USER root$|^RUN rm -f \/etc\/yum.repos.d\/\*\.repo$|^COPY (rhel-dvd|additional)\.repo \/etc\/yum.repos.d\//{next} {print}' context/Containerfile > context/Containerfile.internal
mv context/Containerfile.internal context/Containerfile
/usr/bin/time -f 'TASK9_BUILD_ELAPSED=%E' podman build -f context/Containerfile -t hub.lab.example.com/ee-user-supported:2.2 context
podman run --rm hub.lab.example.com/ee-user-supported:2.2 ansible-galaxy collection list | grep -E 'rhel\.user[[:space:]]+1\.0\.0'
podman image exists hub.lab.example.com/ee-user-supported:2.2
printf 'TASK9_LOCAL_REBUILD_VERIFIED_REMOTE_IMAGE_LEFT_UNCHANGED\n'

printf '\n===== TASK 10: rebuild and verify ee-dyninventory:1.0 =====\n'
cd /home/student/b2
grep -E '^(version: 1|  EE_BASE_IMAGE: ee-29-rhel8:latest|  EE_BUILDER_IMAGE: ansible-builder-rhel8:latest)$' execution-environment.yml
grep -E '^python(36|3-ldap) \[platform:rpm\]$' bindep.txt
ansible-builder create
cp /etc/yum.repos.d/rhel-dvd.repo /etc/yum.repos.d/additional.repo context/
awk '/^FROM /{print; print "USER root"; print "RUN rm -f /etc/yum.repos.d/*.repo"; print "COPY rhel-dvd.repo /etc/yum.repos.d/rhel-dvd.repo"; print "COPY additional.repo /etc/yum.repos.d/additional.repo"; next} /^USER root$|^RUN rm -f \/etc\/yum.repos.d\/\*\.repo$|^COPY (rhel-dvd|additional)\.repo \/etc\/yum.repos.d\//{next} {print}' context/Containerfile > context/Containerfile.internal
mv context/Containerfile.internal context/Containerfile
/usr/bin/time -f 'TASK10_BUILD_ELAPSED=%E' podman build -f context/Containerfile -t hub.lab.example.com/ee-dyninventory:1.0 context
podman run --rm hub.lab.example.com/ee-dyninventory:1.0 rpm -q python36 python3-ldap
podman run --rm hub.lab.example.com/ee-dyninventory:1.0 python3.6 -c 'import ldap; print("TASK10_PYTHON36_LDAP_IMPORT_OK")'
podman image exists hub.lab.example.com/ee-dyninventory:1.0
printf 'TASK10_LOCAL_REBUILD_VERIFIED_REMOTE_IMAGE_LEFT_UNCHANGED\n'

printf 'RERUN_TASKS_7_10_VERIFIED\nTOTAL_ELAPSED_SECONDS=%s\n' "$(( $(date +%s) - START ))"
