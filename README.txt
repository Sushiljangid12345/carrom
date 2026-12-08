CARROM - ANDROID BUILD PROJECT

0) Pehle capacitor.config.json mein "appId" apna unique naam kar lo (jaise com.tumharanaam.carrom).
   Play Store par daalne ke baad ye kabhi change nahi hota.

A) Test APK (debug, sirf apne phone ke liye)
   GitHub > Actions > "Build debug APK" > Run workflow > artifact download karo.

B) Play Store ke liye signed build
   1. Keystore banao (ek baar, PC ya Termux par):
        keytool -genkeypair -v -keystore carrom.jks -alias carrom -keyalg RSA -keysize 2048 -validity 10000
      Is file aur password ka backup safe jagah rakho.
   2. Base64 text nikalo:
        base64 -w0 carrom.jks        (Mac par: base64 -i carrom.jks)
   3. GitHub repo > Settings > Secrets and variables > Actions > New repository secret. Ye 4 banao:
        KEYSTORE_BASE64   = upar wala base64 text
        KEYSTORE_PASSWORD = keystore ka password
        KEY_ALIAS         = carrom
        KEY_PASSWORD      = key ka password
   4. Actions > "Build signed release" > Run workflow.
   5. "carrom-release" artifact mein app-release.aab milega. Play Console mein yehi AAB upload hota hai.
   Har run par versionCode apne aap badhta hai (update ke liye zaroori).
