# v1.2.1 KWin 6.8.4 compatibility

The x86_64 RPMs target Fedora 44 and 45 Plasma Wayland with KWin/Plasma 6.8.4 and Qt/PySide6 6.11.2. Each RPM builds against its distribution's matching development packages. The header provenance manifest records the signed KWin packages and per-release file hashes.

The loader checks the running compositor before importing the version-coupled observer. A mismatch keeps movement and brightness guarding unavailable. The updater checks the Fedora target and installed KWin and Qt packages before starting the package transaction. Runtime dependencies allow normal desktop updates.

The README links to prior builds for older, tested KWin and Qt combinations. A maintained multi-version release would require separate observer builds and runtime tests for each supported KWin and Qt pair, plus package selection by desktop version.

Release validation uses package integrity checks, virtual KWin startup and recovery, warning placement, and isolated upgrade checks for both RPMs. Virtual sessions cover compositor behavior without exercising physical input or monitor hardware.
