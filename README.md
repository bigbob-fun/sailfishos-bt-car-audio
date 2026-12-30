# Car kit and Bluetooth headset with the stock apps of Sailfish OS

Packages for [this forum topic](https://forum.sailfishos.org/t/37374): Media player, Gallery and Phone with a car kit and a headset.

Used on a **Jolla Phone (2026)** only, Sailfish OS 5.2.0.22 and 5.2.0.23, with two cars and a neckband headset. Another car may behave differently.

**This is a beta.** With the same Toyota, earlier builds of the same day were checked in real drives: music, calls, video and ignition off. Two parts were only checked outside the car so far: the new way of waiting for the music channel of the car, and the volume memory as part of this package.

## What it does

**Fixes in Sailfish OS components**

| Problem | Fixed by |
|---|---|
| PulseAudio crashes, or there is no sound, after the car connects | rebuilt `pulseaudio` |
| No sound when the music goes from one Bluetooth device to another | rebuilt `pulseaudio-policy-enforcement` |
| "Unknown" on the car screen, and the car mutes the sound | `sailfishos-bt-car-audio` |
| Next, Previous and seek ignored in the background, wrong length and position on the car screen | patch *Media player: Bluetooth controls* |
| The volume set with the buttons of a headset or a car is lost after a call or a new connection | `sailfishos-bt-car-audio`, service `bt-volume-memory` |

**Rules of my own**, in the service `bt-car-audio`. These are preferences, not bug fixes:

- The car comes before the headset: music, video sound and calls move to the car.
- When the car leaves, music that was playing goes on in the headset, or stays paused without a headset. There is a switch in Settings → Connectivity → Car audio.
- When a car or a headset sends PLAY by itself after connecting, it is cancelled if the music was paused.
- After a call, the music goes on at the same position.
- With two cars connected, the one with the strongest signal is kept. The other one is blocked for a while.

**Good to know**

- A car can take 20 seconds or more to open its music channel. The music stays in the headset until then. After 45 seconds, the phone opens the channel itself, and the music moves once this channel has held 25 seconds: my car closes such channels, then opens its own.
- `bt-volume-memory` never saves a volume of 0. My Toyota announces 0 at each connection. The first time, if you hear nothing, turn the volume up on the car: this level is given back from then on.
- The service sleeps until something happens. In my car, with music, version 1.0.0-7 used about 7 % of one processor core.

Only want the fixes of the sound itself? Install the two `pulseaudio` packages, without `sailfishos-bt-car-audio`.

For videos of Gallery in the car, also install [sailfishos-video-controls](https://github.com/bigbob-fun/sailfishos-video-controls) and turn on its Gallery patch.

## Install

You need [developer mode](https://docs.sailfishos.org/Support/Help_Articles/Enabling_Developer_Mode/) and [Patchmanager](https://openrepos.net/content/patchmanager/patchmanager) 3.x. Back up your data first: two system packages are replaced.

**1. Keep the stock packages**, to be able to go back. In a terminal on the phone, open a root shell with `devel-su`, then:

```
mkdir -p /root/stock-car && cd /root/stock-car
pkcon -p -y download . pulseaudio pulseaudio-policy-enforcement
```

**2. Install.** As root (`devel-su`), download the newest [release](https://github.com/bigbob-fun/sailfishos-bt-car-audio/releases) into a dedicated folder and install from there, so no other package can be touched:

```
mkdir -p ~/bigbob-deployments && cd ~/bigbob-deployments && rm -f ./*.rpm
curl -fsSL https://api.github.com/repos/bigbob-fun/sailfishos-bt-car-audio/releases/latest | grep -oE '"browser_download_url": *"[^"]+\.rpm"' | cut -d '"' -f4 | while read -r u; do curl -JLO "$u"; done
rpm -Uvh ./*.rpm
```

**3. Turn on the patch** *Media player: Bluetooth controls in the background* in Settings → Patchmanager, then restart the phone.

**4. Check the type of your devices** in Settings → Bluetooth → your device: the car must be a "Car kit".

A Sailfish OS update may put the stock packages back: install these again only if they are made for the new version.

## Settings file (optional)

`/home/defaultuser/.config/bt-car-audio.conf`, one setting per line:

```
# address           priority  type (car | headset)  name
AA:BB:CC:DD:EE:FF   10        car                   My car
resume_headset yes
wifi_scan_after_car no
```

- The type in this file comes before the one in Settings. The priority is not used yet.
- `resume_headset`: used until the switch in Settings has been touched.
- `wifi_scan_after_car yes`: forces Wi-Fi scans for 3 minutes after the car has left, if your phone is slow to find your home network.

To keep the car rules without the volume memory: `systemctl disable --now bt-volume-memory` as root. An update of the package turns it on again.

What the service does is written in `/var/log/bt-car-audio.log`. It contains the names of your Bluetooth devices: have a look before you share it.

## Uninstall

As root, then restart the phone:

```
rpm -e sailfishos-bt-car-audio
cd /root/stock-car && rpm -Uvh --oldpackage *.rpm
```

The settings, the volumes and the log are kept. To remove them too:

```
rm -rf /var/lib/bt-car-audio /var/log/bt-car-audio.log* /home/defaultuser/.config/bt-car-audio.conf
```

## Build

- `sailfishos-bt-car-audio`: `./build.sh` in the build shell of the Sailfish OS SDK.
- `pulseaudio` 17.0: from commit `bf731e4a4` of the [Sailfish OS repository](https://github.com/sailfishos/pulseaudio), `git am` the files of `packages/pulseaudio-17.0`, then `sfdk build`.
- `pulseaudio-policy-enforcement` 14.2.50: same steps from commit `1e8c699` of [its repository](https://github.com/sailfishos/pulseaudio-policy-enforcement).

My code is under BSD-3-Clause. The rebuilt packages keep their own licences (LGPL). The Patchmanager patch only contains the differences with the file of Jolla.

*(Written with help from Claude Code; tested and checked by me.)*
