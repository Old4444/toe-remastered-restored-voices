<p align="center"><img src="ToePatcher-Restored-Voices-Banner.png" alt="Tales of Eternia Remastered – Original English Voice Restoration" width="100%"></p>

# Tales of Eternia Remastered – Original English Voice Restoration

> **Game updates and compatibility:** The installer asks you to confirm that your Steam files are clean (freshly installed or verified). v1.1.2 retains support for the December 22, 2026 Steam update (build 27064864) and game version 2.1.0 (build 26274855). Unknown future updates are experimental: they are accepted only when the bank structures, cue and slot mappings and archive checks match. This does not guarantee in-game compatibility. Unknown logo bundles or movie assets are skipped. Never restore an older build's backup over an updated game; verify integrity in Steam instead. For earlier versions and exact compatibility, see the [Game version notice](#game-version-notice) below.

Puts the original **PSP English voice acting** back into *Tales of Eternia Remastered* (Steam).
The patcher builds everything on **your PC**, from **your own** Steam game and **your own** European PSP disc image –
no original game or PSP audio, video or texture file is bundled with the patcher.

*Tales of Eternia is known in the US PS1 release as Tales of Destiny II. The voices restored here come from the PSP version.*

**Current release: [v1.1.2](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v1.1.2)** (January 2, 2027). Adds independent summon voice options for Rem and Destiny, retaining the compatibility checks for Steam builds 27064864 and 26274855. Download `ToePatcher.exe` from the Assets list.

> **Nexus Mods:** files uploaded to Nexus Mods can take several weeks to be reviewed, so the Nexus page may show an older version. The GitHub Release above is the most current download. v1.1.0 was not released on Nexus Mods; its files and release notes remain archived on GitHub.

## About this release - v1.1.2

**New in v1.1.2:** independently mute Rem during the summon (default yes) or the four heroes summoned by Destiny (default no). Neither option changes the caster voice. The title logo displays v1.1.2. In-game feedback on the new mappings is welcome.

v1.1.1 is a **maintenance release** for the December 22 Steam update. It retains the original English voice restoration developed and tested in v1.0.0 and the compatibility work of v1.1.0. The project is not intended to be a 100% exact restoration; some mappings, voices and other original-version details are still unverified.

**New in v1.1.1:** installation progress, elapsed time and periodic activity messages; clear completion, cancellation and error messages. Voice mappings and compatibility rules are unchanged from v1.1.0.

**From v1.1.0 (revisions 1 and 2):** support for the December 22 Steam update; the S00 sound-effect bank is rebuilt from the installed game's own files, preserving the new official sound changes; build-specific verified backups; compatibility checks for future game updates; automatic Steam library detection across drives and native Windows file/folder dialogs for the PSP ISO/CSO, the game folder and FFmpeg. Cancelling a dialog safely stops the relevant step without requiring terminal paths.

### Release history and files

| Patcher release | Purpose |
| --- | --- |
| [TEST 0.1](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/test-0.1) | Archived experimental preview; original game version 2.0.0 |
| [v0.9.0](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v0.9.0) | First stable restoration; 2.0.0, with 2.1.0 file support |
| [v1.0.0](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v1.0.0) | Complete restoration tested in the author's playthrough; game 2.1.0 |
| [v1.1.0 – Revision 2](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v1.1.0) | Compatibility with the December 22 Steam update and the preceding 2.1.0 build, with native Windows dialogs; superseded by v1.1.1 |
| [v1.1.1](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v1.1.1) | Installation progress and completion reporting |
| [v1.1.2](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v1.1.2) | **Current:** independent Rem and Destiny summon voice choices |

The current release's assets contain **ToePatcher.exe** and **THIRD_PARTY_LICENSES.txt**; the exact source is GitHub's automatic "Source code (zip)" for the tag `v1.1.2`. The release notes list the checksums. The v1.1.0 revision 2 and revision 1 files, and GitHub's automatic archives of earlier tags, are preserved for historical reference.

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

- **Setting: mute Rem during the summon.** Defaults to yes (choose no to keep the remaster summon voice).
- **Setting: mute the four heroes summoned by Destiny.** Defaults to no (choose yes to mute Stahn, Leon, Philia and Woodrow). Both settings preserve the caster voice.

The patcher also **alters the game's title logo** (it shows the patch's name and version); this is not part of the voice restoration.

It does **not** change the game's text or translation. The remaster corrected typos and changed some expressions in the text
([Nintendo Life](https://www.nintendolife.com/news/2026/07/bandai-namco-reveals-changes-and-improvements-in-tales-of-eternia-remastered)),
so a restored line can differ slightly from the subtitle on screen.

## Preview

[Trailer: Remastered vs. Restored English voices (YouTube)](https://youtu.be/UkqMeOE7zXE)

## Install

1. Download `ToePatcher.exe` from the Assets list of the [current release](https://github.com/Old4444/toe-remastered-restored-voices/releases/tag/v1.1.2) (not an archived executable or an automatically generated source archive). Put it in **its own folder** (about 1 GB of temporary space is used).
2. *(Only for option 1)* Download an LGPL build of **ffmpeg** for Windows – for example `ffmpeg-n9.0-latest-win64-lgpl-9.0.zip` from
   [BtbN/FFmpeg-Builds](https://github.com/BtbN/FFmpeg-Builds/releases/latest) (choose `win64`, **not** `winarm64`). **You only need one file:** extract the zip, take `bin\ffmpeg.exe` and put that `ffmpeg.exe` **right next to `ToePatcher.exe`** (the other files in the zip are not needed). If you prefer, leave it anywhere and select it when the patcher asks. ffmpeg is **not included** in this download.
3. Run `ToePatcher.exe` and choose:
   - **1 – INSTALL, complete:** voices + title logo + cutscene movies + original opening. Needs ffmpeg and takes about **5 to 10 minutes**, depending on your PC.
   - **2 – INSTALL, without videos:** voices + title logo only. No ffmpeg needed.
4. A window asks for your PSP `.iso` / `.cso` (European release, ULES-00176). Confirm that your Steam game files are clean when asked. The patcher validates the disc image and game banks, extracts and encodes the voices, and installs only compatible files. **Backups of the original files are made first.**
5. Wait for the completion message (the patcher shows progress and elapsed time), then start the game.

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
| 2.1.0 (November 2, 2026; build 26274855) | **v1.1.2** (v1.1.1, v1.0.0 and v1.1.0 revision 2 also work); v0.9.0 also supported the original 2.1.0 files |
| December 22, 2026 update (build 27064864; official version number not yet confirmed) | **v1.1.2** (v1.1.1, v1.1.0 revision 2 also supported); older installers are not fully compatible |
| Future Steam updates | v1.1.2 may work if the bank structures remain compatible; **experimental, not guaranteed** |

The November update left the original voice and S00 sound-effect banks unchanged but changed the title-logo bundles, which earlier versions adapted to. The December update changed the S00 sound-effect bank and title-logo bundles; the original Vo voice bank remained unchanged. Version 1.1.0 and later rebuild S00 using the installed build's own files, preserving the official sound changes. Install and restore were verified for both listed builds using previously prepared audio; the current build's updated logo also passed install and restore tests. A later full v1.1.0 revision 2 installation test passed all 15/15 verification checks. Isolated bank tests for v1.1.1 also passed on both exact Steam builds, and the author tested v1.1.1 on the December 22 build. Future game updates remain unverified.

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

- The executable is **not code-signed**. Microsoft Security Intelligence completed its analysis of ToePatcher v1.1.1 on December 22, 2026, classified the submitted executable as **not malware**, and removed its detection. Other antivirus engines may still report detections. The SHA-256 checksum is provided in the release notes, and the full source code is publicly available for review.
- All source is in this repository and readable. The patcher only reads your files, writes next to itself and in the game's sound, video and logo folders (with backups), and uploads nothing.
- This repository is uploaded by browser only, with no tokens and no GitHub Actions workflows. If you fork it, read every script first.

## Credits

- **Project author:** Old4444
- **AI-assisted development (TEST 0.1, v0.9.0 and v1.0.0):** Claude (Anthropic) – primary development of the original voice restoration and patcher, with additional assistance from ChatGPT (OpenAI).
- **AI-assisted development (v1.1.0 onwards, including v1.1.1):** Arqui (ChatGPT, OpenAI) – game-update compatibility, installer improvements, Windows file and folder selection, validation and documentation.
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
