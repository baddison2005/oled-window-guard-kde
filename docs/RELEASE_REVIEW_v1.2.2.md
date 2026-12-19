# v1.2.2 Fedora Qt updates

The native observer targets KWin 6.8.4 on Plasma Wayland. Build Fedora 44 with Qt and PySide6 6.11.3 and Fedora 45 with 6.12.1. Each RPM records its compiled Qt target in Python diagnostics and native metadata. The loader checks the running compositor before importing the observer.

The updater verifies installed Plasma and PySide6 alongside KWin and Qt before closing OWG. Desktop packages remain free to update independently. Previous RPMs remain available under their original release tags for systems with older desktop packages.

Validation covers separate Fedora builds, RPM payload integrity, upgrade compatibility and virtual compositor checks. Physical movement, cancellation and brightness restoration require a live desktop check.
