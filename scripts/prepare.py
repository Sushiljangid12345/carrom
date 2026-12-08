"""Run after `npx cap add android`: sets API 36 target, version code, and (optionally) release signing."""
import os, re, sys
sign = len(sys.argv) > 1 and sys.argv[1] == "sign"

v = open("android/variables.gradle").read()
v = re.sub(r"targetSdkVersion\s*=\s*\d+", "targetSdkVersion = 36", v)
v = re.sub(r"compileSdkVersion\s*=\s*\d+", "compileSdkVersion = 36", v)
open("android/variables.gradle", "w").write(v)

g = open("android/app/build.gradle").read()
n = os.environ.get("GITHUB_RUN_NUMBER", "1")
g, c = re.subn(r"versionCode\s+\d+", f"versionCode {n}", g)
assert c == 1, "versionCode not found"

if sign:
    block = '''signingConfigs {
        release {
            storeFile file(System.getenv("KEYSTORE_PATH"))
            storePassword System.getenv("KEYSTORE_PASSWORD")
            keyAlias System.getenv("KEY_ALIAS")
            keyPassword System.getenv("KEY_PASSWORD")
        }
    }
    '''
    i = g.index("buildTypes {")
    g = g[:i] + block + g[i:]
    j = g.index("release {", g.index("buildTypes {")) + len("release {")
    g = g[:j] + "\n            signingConfig signingConfigs.release" + g[j:]
open("android/app/build.gradle", "w").write(g)
print("prepared", "(signed)" if sign else "(debug)")
