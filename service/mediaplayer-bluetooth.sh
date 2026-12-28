#!/bin/sh
# Removes the Bluetooth permission of the Media player: its own Bluetooth player has no state and no title, a car
# then shows "Unknown" and mutes the sound. mpris-proxy (part of Sailfish OS) announces the right data instead.
# Works on a copy in /etc/sailjail, made again at each update of the Media player. Usage: enable | disable
src=/usr/share/applications/jolla-mediaplayer.desktop
dst=/etc/sailjail/applications/jolla-mediaplayer.desktop
mark="# sailfishos-bt-car-audio"
case "$1" in
    enable)
        [ -f "$src" ] || exit 0
        if [ -e "$dst" ] && ! grep -qx "$mark" "$dst"; then
            echo "$dst already exists: left alone"; exit 0
        fi
        mkdir -p "${dst%/*}"
        { sed '/^Permissions=/{s/;Bluetooth\(;\|$\)/\1/;s/=Bluetooth;/=/}' "$src"; echo "$mark"; } > "$dst.tmp" && mv -f "$dst.tmp" "$dst" ;;
    disable)
        if grep -qx "$mark" "$dst" 2>/dev/null; then rm -f "$dst"; fi ;;
    *) echo "usage: $0 enable|disable"; exit 1 ;;
esac
