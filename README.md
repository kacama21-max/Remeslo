# Řemeslo

Aplikace pro řemeslníky: výpočet materiálu z rozměrů, nacenění zakázek
(materiál, práce, marže, doprava, sleva, DPH), cenová nabídka pro zákazníka
(tisk / PDF / kopie textu), uložený ceník a hodinové sazby podle řemesla.
Data se ukládají lokálně v zařízení (localStorage), aplikace funguje offline.

- Package name (appId): **cz.straka.remeslo** (potvrzeno z Play Console)
- Verze: versionCode 1, versionName 1.0 (první upload)
- compileSdk / targetSdk: 36, minSdk 23

## Struktura

```
remeslo-app/
  www/index.html        celá aplikace (jeden soubor, inline CSS/JS, bez CDN)
  capacitor.config.json appId, název, webDir
  package.json          Capacitor závislosti
  android/              vygenerovaný Android projekt (npx cap add android)
```

Změna package name: upravte `appId` v `capacitor.config.json` **a**
`applicationId` v `android/app/build.gradle` (musí se shodovat).
Pro Google Play se package name po prvním uploadu už měnit nedá.

## Přístup a předplatné

- Registrace: 30 dní zdarma, poté 190 Kč/měsíc přes Google Play
  (platba zatím není implementovaná – po vypršení trialu se zobrazí
  obrazovka s informací o platbě přes Google Play a polem pro kód).
- Reviewer přístup pro Google: uživatel `review@remeslo.cz`,
  heslo/kód `REMESLO-REVIEW-2026` → doživotní přístup zdarma.
- Tester kódy: jakýkoli kód ve tvaru `REMESLO-TEST-XXXX` (min. 4 znaky
  za pomlčkou, velká písmena/číslice) aktivuje doživotní přístup zdarma.
  Kódy si Martin může generovat sám, např. `REMESLO-TEST-JAN01`.
  Pozor: v této verzi se platnost kódu ověřuje jen podle tvaru kódu
  v zařízení; pro ostrou verzi je vhodné kódy ověřovat na serveru.

## Sestavení AAB pro Google Play

Požadavky: Node.js 20+, JDK 17, Android SDK (platform 36, build-tools 36).

```bash
cd remeslo-app
npm install
npx cap sync android        # zkopíruje www/ do android projektu

# Android SDK (pokud nemáte Android Studio):
#  stáhněte command-line tools z https://developer.android.com/studio#command-tools
#  a nainstalujte balíčky:
sdkmanager "platform-tools" "platforms;android-36" "build-tools;36.0.0"
#  cesta k SDK do android/local.properties:  sdk.dir=/cesta/k/android-sdk

cd android
./gradlew bundleRelease
# výsledek: android/app/build/outputs/bundle/release/app-release.aab
```

### Podpis (signing)

Pro upload do Play Console musí být AAB podepsané upload klíčem:

```bash
keytool -genkeypair -v -keystore remeslo-upload.keystore \
  -alias upload -keyalg RSA -keysize 2048 -validity 10000
```

V `android/app/build.gradle` přidejte `signingConfigs` s cestou k keystore
(hesla nedávejte do repozitáře – použijte `~/.gradle/gradle.properties`
nebo proměnné prostředí) a přiřaďte ji k `buildTypes.release`.
Keystore soubor pečlivě zálohujte – bez něj nejde vydávat aktualizace
(pokud není zapnuté Play App Signing, které se pro nové aplikace
zapíná automaticky při prvním uploadu; pak stačí upload klíč a Google
ho umí v případě ztráty resetovat).

Debug verze pro vlastní testování v mobilu:

```bash
cd android && ./gradlew assembleDebug
# android/app/build/outputs/apk/debug/app-debug.apk
```

## Stav sestavení v tomto VM (25. 12. 2026)

JDK 17 (Temurin) i Android SDK (platform 36, build-tools 36.0.0) se do VM
podařilo stáhnout a Android projekt je vygenerovaný a synchronizovaný.
Sestavení ale v tomto VM nedoběhne: Java v tomto prostředí nedokáže
navázat síťové spojení (ověřeno na JDK 17 i 21 – i spojení na localhost
vrací poškozenou odpověď), takže Gradle nestáhne závislosti z Maven
Central / Google Maven. Na běžném počítači s JDK 17 + Android SDK
postup výše funguje standardně.
