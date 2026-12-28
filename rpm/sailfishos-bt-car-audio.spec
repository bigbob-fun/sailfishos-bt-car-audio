%global debug_package %{nil}
%global patches %{_datadir}/patchmanager/patches
%global settings %{_datadir}/jolla-settings

Name:       sailfishos-bt-car-audio
Summary:    Bluetooth audio rules for a car kit and headsets on Sailfish OS
Version:    1.0.0
Release:    9.bigbob.fun
License:    BSD-3-Clause
URL:        https://github.com/bigbob-fun/sailfishos-bt-car-audio
BuildArch:  noarch
BuildRequires: qt5-qttools-linguist
Requires:   bash
Requires:   bluez5
Requires:   bluez5-tools
Requires:   dconf
Requires:   glib2
Requires:   jolla-mediaplayer
Requires:   patchmanager >= 3.0
Requires:   pulseaudio
Requires:   python3-dbus
Requires:   python3-gobject
Requires:   systemd

%description
- a system service: the car comes before the headset for music, video sound and
  calls, automatic PLAY commands are cancelled, one volume for each device
- a page in Settings > Connectivity > Car audio
- a system service that gives back the own volume of each Bluetooth device
- the Media player no longer announces its own incomplete Bluetooth player
- a Patchmanager patch for the Media player, to be turned on in
  Settings > Patchmanager: controls and position in the background

%prep
%setup -q -c -T
cp -r %{_sourcedir}/../service %{_sourcedir}/../settings %{_sourcedir}/../patches %{_sourcedir}/../LICENSE .

%build
lrelease -idbased settings/bigbob-car-audio.ts -qm settings/bigbob-car-audio.qm
lrelease -idbased settings/bigbob-car-audio-fr.ts -qm settings/bigbob-car-audio-fr.qm

%install
d=%{buildroot}%{_libexecdir}/bt-car-audio
install -d $d
install -m 755 service/bt-car-audio service/bt-volume-memory service/gallery-bt-relay service/mediaplayer-bluetooth.sh $d/
install -D -m 644 service/bt-car-audio.service %{buildroot}/usr/lib/systemd/system/bt-car-audio.service
install -D -m 644 service/bt-volume-memory.service %{buildroot}/usr/lib/systemd/system/bt-volume-memory.service
install -D -m 644 service/bt-car-choice@.service %{buildroot}/usr/lib/systemd/user/bt-car-choice@.service
install -D -m 644 settings/bigbob-car-audio.json %{buildroot}%{settings}/entries/bigbob-car-audio.json
install -D -m 644 settings/CarAudioSettings.qml %{buildroot}%{settings}/pages/bigbob-car-audio/CarAudioSettings.qml
install -d %{buildroot}%{_datadir}/translations
install -m 644 settings/*.qm %{buildroot}%{_datadir}/translations/
for p in patches/*; do
    install -d %{buildroot}%{patches}/${p##*/}
    install -m 644 $p/patch.json $p/unified_diff.patch %{buildroot}%{patches}/${p##*/}/
done
install -D -m 644 LICENSE %{buildroot}%{_datadir}/licenses/%{name}/LICENSE

%post
%{_libexecdir}/bt-car-audio/mediaplayer-bluetooth.sh enable || :
systemctl daemon-reload >/dev/null 2>&1 || :
systemctl enable bt-car-audio.service bt-volume-memory.service >/dev/null 2>&1 || :
systemctl restart bt-car-audio.service bt-volume-memory.service >/dev/null 2>&1 || :

%triggerin -- jolla-mediaplayer
%{_libexecdir}/bt-car-audio/mediaplayer-bluetooth.sh enable || :

%preun
if [ "$1" -eq 0 ]; then
    systemctl disable --now bt-car-audio.service bt-volume-memory.service >/dev/null 2>&1 || :
    busctl --system --timeout=30 call org.SfietKonstantin.patchmanager \
        /org/SfietKonstantin/patchmanager org.SfietKonstantin.patchmanager \
        unapplyPatch s bigbob.fun-mediaplayer-bt-controls >/dev/null 2>&1 || :
    %{_libexecdir}/bt-car-audio/mediaplayer-bluetooth.sh disable || :
fi

%postun
systemctl daemon-reload >/dev/null 2>&1 || :

%files
%{_libexecdir}/bt-car-audio
/usr/lib/systemd/system/bt-car-audio.service
/usr/lib/systemd/system/bt-volume-memory.service
/usr/lib/systemd/user/bt-car-choice@.service
%{settings}/entries/bigbob-car-audio.json
%{settings}/pages/bigbob-car-audio
%{_datadir}/translations/bigbob-car-audio*.qm
%{patches}/bigbob.fun-mediaplayer-bt-controls
%{_datadir}/licenses/%{name}

%changelog
* Mon Dec 28 2026 Stéphane COLIN <bigbob.fun@gmail.com> 1.0.0-9.bigbob.fun
- Own volume of each Bluetooth device remembered and given back (service bt-volume-memory)

* Mon Dec 28 2026 Stéphane COLIN <bigbob.fun@gmail.com> 1.0.0-8.bigbob.fun
- Car: left 45 s to open its music channel itself; the music leaves the headset only once a channel opened by the phone has held 25 s
- Service no longer woken by the sounds of other applications (each key of the keyboard)

* Mon Dec 28 2026 Stéphane COLIN <bigbob.fun@gmail.com> 1.0.0-7.bigbob.fun
- In a car, the service sleeps until an event (sound, link, call, player) instead of checking everything every 3 s
- Cheaper reading of the players

* Mon Dec 28 2026 Stéphane COLIN <bigbob.fun@gmail.com> 1.0.0-6.bigbob.fun
- Video: the button of a headset that sends Play while the video plays now pauses it
- In a car, the relay follows the application that plays (Gallery or Media player)
- Call in a car: the music is played again even if the car paused it some seconds before the call
- Call in a car: nothing heard in the headset when the music comes back
- Car music channel lost and back while the music is paused: automatic PLAY cancelled
- A car is given 22 s to open its music channel itself, then the phone opens it (output selected at once)

* Mon Dec 28 2026 Stéphane COLIN <bigbob.fun@gmail.com> 1.0.0-1.bigbob.fun
- First public release
