# Android emulator for app-only store tasks

Goal ID: goal_5e0551e0c15f
Goal slug: android-emulator-for-app-only-store-tasks

## Description
Set up an Android emulator (candidate host: the existing android-dev VM 201 on saopaulo) so Felix can operate app-only flows that have no website equivalent — first test case is the Jewel-Osco app's DriveUp & Go 'I'm on my way' / 'I'm here' check-in, which Jewel's email and Albertsons' site both describe as app-only. Same class of problem as Temu dual-account handling. Sign-ins are banked once in the emulator profile; driving is via ADB/UI automation, to be verified live before relying on it for a real pickup.
