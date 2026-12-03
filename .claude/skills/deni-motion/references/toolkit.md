# Құралдар (плагин + скилл), 5 қадам

| № | Құрал | Не үшін | Орнату / тексеру |
|---|---|---|---|
| 01 | **Hyperframes** | HTML → видео: титрлер, кинетика, графика, композиция рендері | `npm i hyperframes` → `npx hyperframes --help` (init, add, catalog, preview, render) |
| 02 | **Whisper** | Сөзді тану: субтитр, сөздердің уақыты, паузалар мен «ээ/мм» табу | `pip install faster-whisper`; модель `large-v3`, `language='kk'`, `word_timestamps=True`. Желі: `HF_HUB_DISABLE_XET=1`. Аудионы алдымен WAV 16 кГц моноға шығарып, numpy массивімен беру |
| 03 | **FFmpeg** | Кесу, масштаб (lanczos), түс, дыбыс миксі (sidechain, loudnorm −14 LUFS), экспорт MP4 H.264 | жүйеде бар: `ffmpeg -version` |
| 04 | **Remotion** | React → видео: күрделі анимация, деректерге байланған шаблондар | `npm i remotion @remotion/cli @remotion/renderer` → `npx remotion render` |
| 05 | **Python** | Автоматтандыру: Whisper, музыка/SFX синтезі (numpy, mido + fluidsynth), талдау | `python3 --version`; аудио: `apt-get install fluidsynth fluid-soundfont-gm`, `pip install mido` |

## Тәртіп
1. **Whisper**: сөз бен паузаларды тап, субтитр мәтінін ал (сөздерді өзгертпе, күмәнді жерді пайдаланушыдан сұра).
2. **FFmpeg**: паузаларды кес, клиптерді битке кес, түпнұсқадан шығынсыз кадрлар (PNG) шығар.
3. **Hyperframes** (немесе **Remotion**): графика, субтитр, хук, эффектілер; эскиз кадрлары → «иә» → рендер.
4. **Python + FFmpeg**: музыка, SFX, микс, соңғы экспорт, обложка PNG.
