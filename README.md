# GreenGuardian Final Package (All-in-One)
## Features included
- Python mock inference + SQLite voucher demo
- Pretrained .tflite model included for Flutter integration
- Flutter UI skeleton
- Build scripts for APK and demo
- Fully runnable offline, no APIs required

## How to Run

### Python mock demo
cd E:\GreenGuardian_final
python mock_inference\mock_infer.py sample_images\apple_organic.jpg
python voucher_demo\voucher_demo.py init
python voucher_demo\voucher_demo.py adduser Alice

### Flutter App
cd flutter
flutter pub get
flutter run

### Build APK
build_apk.bat

