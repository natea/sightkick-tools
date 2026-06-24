# sightkick-tools

Companion tools for [SightKick](https://github.com/tonygoldcrest/sightkick), a drum sightreading game.

## Tools

### demucs-split

Standalone binary that SightKick downloads to split a mixed song into stems (drums, bass, vocals, other) so the recorded drum track can be muted during play. Built from [Demucs](https://github.com/adefossez/demucs) and packaged with PyInstaller. No Python installation required.

**Platforms:** macOS (Apple Silicon), Windows (x64)

The binary is downloaded automatically from within the app via **Settings → Get stem splitter**.

## License

This project is licensed under [MIT](LICENSE).

The distributed binary includes [Demucs](https://github.com/adefossez/demucs) by Meta Platforms, Inc., also under the MIT license. See [LICENSES/demucs](LICENSES/demucs).

The binary also bundles FFmpeg shared libraries (pulled in via torchcodec). A
default Homebrew FFmpeg build links GPL-licensed components (e.g. libx264,
libx265), which makes the resulting binary subject to the **GPL**. If MIT-only
distribution matters, build/bundle an LGPL FFmpeg without GPL codecs — stem
splitting only decodes audio (mp3/wav/flac) and encodes mp3 (libmp3lame, LGPL),
so the GPL video codecs are not actually needed.

## Building from source

Requires Python 3.11, a system FFmpeg install (Homebrew `ffmpeg` on macOS), and
the following packages:

```sh
pip install demucs pyinstaller torchcodec
./build.sh
# Output: dist/demucs-split/
```

`torchcodec` is installed explicitly because `torchaudio.load()` delegates to it
at runtime but neither `demucs` nor `torchaudio` declare it as a dependency.
`build.sh` passes `--collect-all torchcodec`, which bundles torchcodec, its
native libraries, and — by following their rpath to the system FFmpeg — the
FFmpeg shared libraries, producing a self-contained binary that needs no FFmpeg
or Python on the target machine.

## Releases

Releases are triggered manually from the Actions tab (provide a version number). The workflow builds both platforms, signs and notarizes the macOS binary, and publishes artifacts to a GitHub release.
