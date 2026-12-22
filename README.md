<p align="center"><img src="ToePatcher-Restored-Voices-Banner.png" alt="Tales of Eternia Remastered – Original English Voice Restoration" width="100%"></p>

# Tales of Eternia Remastered – Original English Voice Restoration

> **Game updates and compatibility:** The installer asks you to confirm that your Steam files are clean (freshly installed or verified). Unknown future updates are experimental: they are accepted only when the bank structures, cue and slot mappings and archive checks match. This does not guarantee in-game compatibility. Unknown logo bundles or movie assets are skipped. Never restore an older build's backup over an updated game; verify integrity in Steam instead. The upcoming v1.1.1 is tested with the December 22, 2026 Steam update (build 27064864) and remains pending security review. For earlier versions and exact compatibility, see the [Game version notice](#game-version-notice) below.

Puts the original **PSP English voice acting** back into *Tales of Eternia Remastered* (Steam).
The patcher builds everything on **your PC**, from **your own** Steam game and **your own** European PSP disc image –
no original game or PSP audio, video or texture file is bundled with the patcher.

*Tales of Eternia is known in the US PS1 release as Tales of Destiny II. The voices restored here come from the PSP version.*

**Current release: [v1.1.0 – Revision 2](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v1.1.0)** (December 22, 2026). This is the maintenance release for the latest Steam game build (27064864), while retaining verified bank compatibility with game version 2.1.0 (build 26274855).

> **Security review:** The unsigned revision 2 executable has been submitted to Microsoft for review of a detection; the result is pending. The prior Nexus file is still awaiting Nexus review. Do not disable security protection or ignore warnings while the analysis is pending. We will update the notice when a result is received.

> **Upcoming v1.1.1 (review build):** The next maintenance release adds installation progress, elapsed time and clear completion reporting. The author tested it on Steam build 27064864 (December 22, 2026); isolated voice-bank installation and restore tests passed on both builds 26274855 and 27064864. The previous v1.1.0 revision 2 also passed a full installation test (15/15 verification checks). Microsoft and Nexus review are pending; the v1.1.1 executable has not been publicly released. See the [review branch](https://github.com/Old4444/toe-remastered-restored-voices/tree/v1.1.1-review) for the upcoming source. v1.1.0 was not released on Nexus Mods; its historical files and release notes remain archived on GitHub. Functional tests are not security clearance.

## About this release – v1.1.0 (revision 2)

The current release is a **game-update compatibility and installer update**. It retains the original English voice restoration developed and tested in v1.0.0. The project is not intended to be a 100% exact restoration; some mappings, voices and other original-version details are still unverified.

**Revision 1** introduced support for the December 22 Steam update, preserves the new official sound effects when rebuilding the S00 bank, and adds compatibility checks for future game updates. It uses build-specific verified backups.

**Revision 2** keeps those changes and improves the Windows installer: it detects Steam libraries across drives and uses native file/folder selection dialogs for the PSP ISO/CSO, the game folder if auto-detection fails, and FFmpeg if needed. Cancelling a dialog safely stops the relevant step without requiring terminal paths.

### Release history and files

| Patcher release | Purpose |
| --- | --- |
| [TEST 0.1](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/test-0.1) | Archived experimental preview; original game version 2.0.0 |
| [v0.9.0](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v0.9.0) | First stable restoration; 2.0.0, with 2.1.0 file support |
| [v1.0.0](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v1.0.0) | Complete restoration tested in the author's playthrough; game 2.1.0 |
| [v1.1.0 – Revision 2](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v1.1.0) | **Current published:** compatibility with the December 22 Steam update and preceding 2.1.0 build, with native Windows dialogs; executable under review |
| v1.1.1 (upcoming) | Same tested builds, installation progress and completion reporting; pending review |

The current release's assets contain **ToePatcher.exe** (revision 2), **SourceCode-1.1.0-R2.zip** (the exact source used to build revision 2), and **THIRD_PARTY_LICENSES.txt**. ToePatcher-1.1.0-R1.exe and GitHub's automatically generated source archives are preserved for historical reference; the original tag refers to revision 1. The current release notes list checksums and test results.

The project is partly driven by childhood memories of the original game. The goal is to get as close as possible to the original English voice experience through research, file analysis and practical testing, within the time and resources available.

## What it restores

- **All story events:** 1,347 voice lines in 36 event groups.
- **All original skits (the hint skits that tell you where to go):** 79 skits (H001–H079).
- **All battle and minigame voices** in the game's voice bank (`Vo.acb`): 946 cues – 868 with the PSP voice and 78 deliberately muted (no matching line, or silent on the PSP) – plus the **hit/damage sounds** of the sound-effect bank (S00): 52 slots, 40 with the PSP sound and 12 silent. Summons included.
- In total, **more than 2,300 voice lines** replaced.
- **Cutscene movies 01 (English), 15 and 24**: the sound is replaced with the PSP sound (the video is untouched).
- **The original opening video**, rebuilt from the opening already in your game plus the PSP audio.
- **Setting: mute the skits that exist only in the remaster.** These skits have no English PSP voice. The installer asks about it and the answer is **yes by default**; you can choose *no* to keep the remaster voice in them. *Side effect of muting:* in those skits the characters' mouths stay closed and some expressions may look odd.
- **Setting: mute Cless, Arche, Sekundes and Valkyrie.** The PSP has no voice or sound for them in battle (Cless, Arche and Sekundes are silent; Valkyrie only has hit/damage sounds, which are restored). The installer asks about each of the four; the answer is **yes (muted) by default**, as in the PSP. Answer *no* to keep the remaster voices and sounds for that character.

The patcher also **alters the game's title logo** (it shows the patch's name and version); this is not part of the voice restoration.

It does **not** change the game's text or translation. The remaster corrected typos and changed some expressions in the text
([Nintendo Life](https://www.nintendolife.com/news/2026/07/bandai-namco-reveals-changes-and-improvements-in-tales-of-eternia-remastered)),
so a restored line can differ slightly from the subtitle on screen.

## Preview

[Video: the restored opening and a battle (YouTube)](https://youtu.be/mdY7Q3VYdJI)

## Install

1. **Once the security review is resolved**, use the revision 2 `ToePatcher.exe` in the [current release](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v1.1.0) Assets list (not the archived R1 executable or automatically generated source archive). Put it in **its own folder** (about 1 GB of temporary space is used).
2. *(Only for option 1)* Download an LGPL build of **ffmpeg** for Windows – for example `ffmpeg-n9.0-latest-win64-lgpl-9.0.zip` from
   [BtbN/FFmpeg-Builds](https://github.com/BtbN/FFmpeg-Builds/releases/latest) (choose `win64`, **not** `winarm64`). **You only need one file:** extract the zip, take `bin\ffmpeg.exe` and put that `ffmpeg.exe` **right next to `ToePatcher.exe`** (the other files in the zip are not needed). If you prefer, leave it anywhere and select it when the patcher asks. ffmpeg is **not included** in this download.
3. Run `ToePatcher.exe` and choose:
   - **1 – INSTALL, complete:** voices + title logo + cutscene movies + original opening. Needs ffmpeg and takes about **5 to 10 minutes**, depending on your PC.
   - **2 – INSTALL, without videos:** voices + title logo only. No ffmpeg needed.
4. A window asks for your PSP `.iso` / `.cso` (European release, ULES-00176). Confirm that your Steam game files are clean when asked. The patcher validates the disc image and game banks, extracts and encodes the voices, and installs only compatible files. **Backups of the original files are made first.**
5. Start the game.

If the game folder is not found automatically, a window asks you to select it.
To undo the patch on the same validated game build: run the patcher again and choose **3 – RESTORE**. If the build or files changed, use Steam's *Verify integrity of game files* instead.

**How the opening and the movies work:** nothing is downloaded. The patcher reads the videos that are **already in your Steam game**, cuts and reorders the opening following a list of cut points ([`edl_final.json`](edl_final.json), included in this repository), puts the PSP audio from **your disc** on it and writes it back in the game's format. It needs the **original** files from Steam: if another mod replaced them, run *Verify integrity of game files* first.

## Requirements

- Windows and the Steam game *Tales of Eternia Remastered* (unmodified – use *Verify integrity* first). Supported original bank sets: Steam 2.1.0 (build 26274855) and December 22 update (build 27064864).
- Your own dump of the **European PSP release (ULES-00176)**. Please do not ask for, or post, links to dumps here.
- `ffmpeg` only for the complete install (option 1). Nothing else needs to be installed. (`VGAudioCli`, included, may need .NET Framework 4.5.1+ – *inference, not verified on every PC*.)

## Game version notice

| Game version / Steam build | Recommended patch version |
| --- | --- |
| 2.0.0 (launch version) | v0.9.0 (legacy stable release); TEST 0.1 is archived and experimental |
| 2.1.0 (November 2, 2026; build 26274855) | v1.0.0 or v1.1.0 revision 2; v0.9.0 also supported the original 2.1.0 files |
| December 22, 2026 update (build 27064864; official version number not yet confirmed) | **v1.1.0 revision 2**; older installers are not fully compatible |
| Future Steam updates | v1.1.0 may work if the bank structures remain compatible; **experimental, not guaranteed** |

The November update left the original voice and S00 sound-effect banks unchanged but changed the title-logo bundles, which earlier versions adapted to. The December update changed the S00 sound-effect bank and title-logo bundles; the original Vo voice bank remained unchanged. Version 1.1.0 rebuilds S00 using the installed build's own files, preserving the official sound changes. Install and restore were verified for both listed builds using previously prepared audio; the current build's updated logo also passed install and restore tests. A later full v1.1.0 revision 2 installation test passed all 15/15 verification checks. Isolated bank tests for upcoming v1.1.1 also passed on both exact Steam builds, and the author tested v1.1.1 on the December 22 build. Future game updates remain unverified.

Start with clean, Steam-verified game files. For a known Steam build, the original file hashes must match. For an untested future build, a new hash alone is not a reason to reject installation, but the bank structure, cue/slot mappings and archive integrity must match; incompatible layouts are refused. Never restore an older build's backup over an updated game. If a future update breaks the patch, verify game files in Steam and open an Issue with the Steam build ID and patch version.

## Notice about AI

AI assistance was used in the development of this project. AI tools (Claude by Anthropic and ChatGPT by OpenAI) helped with code, build tools, research, troubleshooting and documentation.
The project was created by its author, who is not a professional programmer. Its development is validated primarily through practical testing, including file integrity checks, in-game verification and installation/restore tests.
The full source code is in this repository for anyone who wants to inspect it. The promotional banner was also created with AI assistance; the restored voices themselves are **not AI-generated**. Original game files are not distributed. The built-in restore option validates the matching build and backups; Steam integrity verification can restore stock files.

## FAQ

**Why aren't the voices included?**
They are copyrighted game material. The patcher extracts them from a disc image you already own, so nothing protected is uploaded here.

**Where do I get the disc image?**
I can't help with that, and I'll remove any request or link to one.

**Cless, Arche, Sekundes or Valkyrie make no sound in battle.**
That is how the PSP is: the installer mutes them by default. Run it again and answer *no* for that character to hear the remaster sounds (restore first if you already installed).

**Does it change the text?**
No. Only voices, movie/opening audio and the title logo (which is altered).

**Some skits are silent and the characters' mouths stay closed.**
Those are the skits that exist only in the remaster, muted by the installer's default setting. To hear the remaster voice in them, run the installer again and answer *no* to the "mute" question (restore first if you already installed).

## Trust and safety

- The executable is **not code-signed**. Revision 2 was scanned locally with Kaspersky with no detections, but VirusTotal reported detections including Microsoft Defender; this is not a guarantee of safety, and the Microsoft security review is pending. The SHA-256 is listed in the release notes for file identification, not as proof of safety. Keep security software enabled and wait for the review if your antivirus warns.
- All source is in this repository and readable. The patcher only reads your files, writes next to itself and in the game's sound, video and logo folders (with backups), and uploads nothing.
- This repository is uploaded by browser only, with no tokens and no GitHub Actions workflows. If you fork it, read every script first.

## Credits

- **Project author:** Old4444
- **AI-assisted development (TEST 0.1, v0.9.0 and v1.0.0):** Claude (Anthropic) – primary development of the original voice restoration and patcher, with additional assistance from ChatGPT (OpenAI).
- **AI-assisted development (v1.1.0, revisions 1 and 2 onwards):** Arqui (ChatGPT, OpenAI) – game-update compatibility, installer improvements, Windows file and folder selection, validation and documentation.
- **Banner artwork:** AI-generated by Arqui (ChatGPT, OpenAI), inspired by the official Tales of Eternia character designs. The [original banner](banner.png) is preserved.
- **Testing:** u/CallMeKingDestro (Reddit) – tested the first test version and confirmed the patch works.
- **Additional testing of the 0.9.0 installer:** a friend who preferred not to be named. Thank you!
- **Special thanks to my wife**, who helped identify Max's attack sounds.
- [VGAudio](https://github.com/Thealexbarney/VGAudio) by Alex Barney (MIT) – HCA encoding, included unmodified.
- [CriCodecs](https://github.com/Youjose/CriCodecs) by Youjose – used early in the project for conversion tests; thanks for the permission to use it. It is not part of the patcher.
- [FFmpeg](https://ffmpeg.org) – external program that you download yourself; not distributed here.
- Thanks to everyone who has shared bug reports and feedback; they help me improve the project when time and resources allow.

## Help testing

Open an **Issue** with: what you played (scene / battle / character), what you heard, and the console output if something failed. Reports are welcome, though I can't promise a response or a fix.
Short recordings of *your own* are fine; please do not upload extracted game audio.

## Legal

Unofficial fan project, not affiliated with the rights holders. *Tales of Eternia* and related material belong to their owners.
This repository contains the patcher source, tables (cue names, indexes, gains, cut lists), hashes, documentation, promotional artwork and credited tools. It does not include original game or PSP audio, videos or textures. I am not a lawyer.

## License

Own code (scripts, tables, docs): MIT, see [LICENSE](LICENSE). This license does **not** cover any game, PSP or third-party material.
Third-party components: see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
