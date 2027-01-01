#!/bin/sh

# SPDX-FileCopyrightText: 2026-2027 project516 <project516@project516.dev>
#
# SPDX-License-Identifier: GPL-3.0-or-later

# Fails unless version.txt, the deb control file, the RPM spec and its newest
# changelog entry carry the same version. Pass a release tag to check it too.
# Usage: scripts/check-version.sh [tag]

set -e

spec=fedora-package/SPECS/numberguessinggame.spec
app=$(cat app/src/main/resources/version.txt)
deb=$(sed -n 's/^Version: *//p' debian-package/DEBIAN/control)
rpm=$(sed -n 's/^Version: *//p' "$spec")
log=$(sed -n '/^%changelog/{n;s/.* - \(.*\)-[0-9][0-9]*$/\1/p;q;}' "$spec")

status=0
for pair in "debian control:$deb" "RPM spec:$rpm" "RPM changelog:$log" ${1:+"release tag:$1"}; do
    if [ "${pair#*:}" != "$app" ]; then
        echo "Version mismatch: version.txt has '$app', ${pair%%:*} has '${pair#*:}'"
        status=1
    fi
done
[ "$status" -eq 0 ] && echo "Version $app matches everywhere"
exit "$status"
