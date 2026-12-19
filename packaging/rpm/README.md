# Fedora RPM build

The RPM includes the Python/Qt dashboard, settings schema, desktop entry, icon,
warning sound and KWin package with its passive native observer. Test injectors
are not installed. Native builds target KWin 6.8.4 and Qt 6.11.3 on Fedora 44 or Qt 6.12.1 on Fedora 45, while runtime
dependencies do not pin desktop package versions. Before importing the optional
native plugin, the loader checks the running compositor's KWin and Qt versions
through D-Bus supportInformation. Unknown or mismatched versions leave guarding
unavailable. The companion's tested-version checks remain in place. The optional
private plugin is excluded from RPM ELF dependency/provides generation so it
cannot retain an obsolete KWin SONAME after a desktop ABI transition.
Python/PySide6 are provided by the system. The app starts paused and login startup
is opt-in.

Install the matching development dependencies listed in [SOURCE.md](../../SOURCE.md),
plus `rpm-build`, then build from the source root. Run the build separately in
Fedora 44 and Fedora 45 environments so the RPM uses the matching libraries
and distribution macros.

```sh
owg_source=$PWD
rpm_top=$(mktemp -d /tmp/owg-rpm.XXXXXX)
mkdir -p "$rpm_top"/{SOURCES,SPECS,BUILD,BUILDROOT,RPMS,SRPMS,tmp}
(cd "$rpm_top/SOURCES" && python3 "$owg_source/packaging/rpm/make-source.py")
rpmbuild -ba --define "_topdir $rpm_top" --define "_tmppath $rpm_top/tmp" packaging/rpm/oled-window-guard.spec
```

The resulting binary RPM is under `$rpm_top/RPMS/x86_64/`; corresponding source
RPM is under `$rpm_top/SRPMS/`. Retain the source archive with binary releases.
The builder verifies native source and binary hashes. The RPM records hashes
again after its ELF processing so metadata describes shipped bytes.

An extracted matching development prefix may be supplied with
`--define 'owg_native_prefix /absolute/path/to/usr'`. This compiles the native
observer from source against that prefix and installed matching runtime libraries.
`--define 'owg_release N'` chooses a package release number. The optional
`owg_native_module` override reuses an already validated native module for
private lifecycle development; official builds compile it afresh.

The original KDE implementation is GPL-3.0-or-later; shared schema and protocols
are MIT. The package includes full notices. See [source instructions](../../SOURCE.md).
The release RPMs are unsigned. The GitHub release provides SHA-256 checksums and
corresponding source. No signing rehearsal key is used as a release identity.

Private RPM runtime validation uses an extracted payload and isolated KWin:

```sh
python3 tests/integration/run_rpm_runtime.py /path/to/release.rpm
```

This requires the supported desktop runtime. Historical DNF/signing runners in
`tests/integration/` are development tools requiring their documented private
artifacts and isolation; they are not an installation procedure for users.
