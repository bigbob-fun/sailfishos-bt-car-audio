#!/bin/sh
# Run inside the Sailfish OS SDK build shell, from the top of this repository.
# The package ends up in RPMS/noarch/.
set -e
top="$PWD"
rpmbuild -bb --define "_sourcedir $top/rpm" --define "_topdir $top/rpmbuild" \
    --define "_rpmdir $top/RPMS" rpm/sailfishos-bt-car-audio.spec
