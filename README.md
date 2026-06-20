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

## Building from source

Requires Python 3.11 and the following packages:

```sh
pip install demucs pyinstaller
./build.sh
# Output: dist/demucs-split/
```

## Releases

Releases are triggered manually from the Actions tab (provide a version number). The workflow builds both platforms, signs and notarizes the macOS binary, and publishes artifacts to a GitHub release.
