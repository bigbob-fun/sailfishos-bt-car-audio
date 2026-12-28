// Car audio settings (bigbob.fun) - Settings page for the root service bt-car-audio.
// The switch is stored in dconf (/bigbob/car-audio/resume_headset); the service reads it
// first and falls back to "resume_headset yes|no" in ~/.config/bt-car-audio.conf.
import QtQuick 2.6
import Sailfish.Silica 1.0
import Nemo.Configuration 1.0

Page {
    id: page

    ConfigurationValue {
        id: resumeHeadset
        key: "/bigbob/car-audio/resume_headset"
        defaultValue: true
    }

    SilicaFlickable {
        anchors.fill: parent
        contentHeight: content.height + Theme.paddingLarge

        Column {
            id: content
            width: parent.width

            PageHeader {
                //% "Car audio"
                title: qsTrId("bigbob_car_audio-he-title")
            }

            TextSwitch {
                checked: resumeHeadset.value
                automaticCheck: false
                //% "Resume music in the headset"
                text: qsTrId("bigbob_car_audio-la-resume_headset")
                //% "When the car disconnects (engine off) while music was playing, playback continues in the Bluetooth headset if it is connected. When off, the music stays paused."
                description: qsTrId("bigbob_car_audio-la-resume_headset_description")
                onClicked: resumeHeadset.value = !checked
            }
        }
        VerticalScrollDecorator {}
    }
}
