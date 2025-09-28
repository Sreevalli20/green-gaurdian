@echo off
flutter build apk --release
if not exist E:\GreenGuardian_final\builds mkdir E:\GreenGuardian_final\builds
copy build\app\outputs\flutter-apk\app-release.apk E:\GreenGuardian_final\builds\
echo APK copied to E:\GreenGuardian_final\builds
pause
