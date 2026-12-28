# Changelog

## 1.2.3 — 2026-12-28

- Preserve pending movement and brightness resume requests across a delayed native poll during lock or sleep.
- Keep the adapter watchdog independent of the shorter dashboard timeout. Confirm persistent silence after unlock before replacing a loaded adapter.
- Log the recovery reason to distinguish missing scripts from prolonged heartbeat loss.

## 1.2.2 — 2026-12-19

- Rebuild for KWin and Plasma 6.8.4 with Qt and PySide6 6.12.1 on Fedora 45 and 6.11.3 on Fedora 44.
- Check Plasma and PySide6 alongside KWin and Qt before installing an upgrade.

## 1.2.1 — 2026-12-07

- Restore movement and brightness guarding on Fedora 44 and 45 with KWin/Plasma 6.8.4 and Qt/PySide6 6.11.2.
- List previous OWG releases for older, previously tested KWin versions.

## 1.2.0 — 2026-11-26

- Publish separate Fedora 44 and 45 RPMs from the same source. Both target KWin/Plasma 6.8.3 and Qt/PySide6 6.11.2.
- Select updates for the running Fedora release and verify the Fedora target before download and installation.
- Update the About page and dependency diagnostics for the supported desktop versions.

## 1.1.0 — 2026-11-12

- Add Warning dialog position under Safety & alerts: Top left, Top centre, Top right and Random within top 25%.
- Choose a fresh random location for each movement or Restore warning and keep it fixed throughout its countdown. Respect the display work area and fit the whole card in the top quarter where possible; short displays use the top edge and horizontal variation.
- Preserve top-centre placement for existing settings. All movement, warning visibility, input cancellation, dimming and Restore safety checks remain in place.

## 1.0.8 — 2026-11-02

- Restore KDE theme integration when OWG starts from a terminal or background launcher without desktop theme environment variables.
- Use the configured KDE dark or light palette instead of Qt’s default light palette; retain explicit QT_QPA_PLATFORMTHEME overrides and live palette updates.
- Declare the unversioned plasma-integration runtime dependency. Movement, brightness guarding and native compatibility checks are unchanged.

## 1.0.7 — 2026-11-02

- Support Plasma’s version 4 menu exporter as well as Qt’s version 2, restoring Cairo-Dock live menu attachment after the Plasma update.
- Rebuild and validate the native observer for KWin/Plasma 6.8.2 and Qt/PySide6 6.11.2 on Fedora 44.
- Permit KWin and Qt runtime packages to update together instead of pinning KDE to obsolete versions. Exclude optional native ELF dependencies from automatic RPM requirements/provides.
- Verify the running KWin and Qt before importing the version-coupled native plugin; missing, ambiguous, failed, timed-out or mismatched checks refuse loading.
- Declare native build targets separately from runtime package constraints and validate those declarations in the updater, retaining legacy release validation.

## 1.0.6-2 recovery packaging — 2026-11-02

- Remove exact KWin and Qt runtime package requirements so KDE can update together.
- Verify the running KWin/Qt versions before loading the optional native plugin;
  missing, ambiguous, mismatched, failed or timed-out checks refuse loading.
- Retain the tested 6.7.5 native target and companion safety checks. This package
  does not claim KWin 6.8.2 guarding support; rebuild and desktop validation follow
  after KDE recovery.

## 1.0.6 — 2026-10-23

- Make Restore last move and the shared Restore previous position menu action follow the most recent verified move on any monitor, independently of Overview selection.
- Name that monitor in the menu and switch Overview to it when restoring so the restore preview is visible.
- Retain one verified last-move record and all existing writer, geometry, guarding and warning checks.

## 1.0.5 — 2026-10-23

- Name individual monitors in Move now, Dim now and Restore brightness menu actions; targets are independent of Overview selection.
- Add scoped brightness restoration with independent holds and retain Restore brightness on all displays.
- Keep shell panel/dock/menu clicks and focus changes from clearing monitor dimming or resetting application timers. Use the native pointer recipient to respect transparent dock input regions.
- Enable monitor restore entries only while their rendered dimming is active; remove disconnected targets and retain guard/readiness checks.

## 1.0.4 — 2026-10-23

- Keep the companion-owned compositor runtime separate from the disabled KWin package toggle, preserving guards across Window Layouts saves and KWin reconfiguration.
- Recover registered but silent runtimes and retry failed starts without requiring a dashboard restart. Unexpected runtime loss recovers paused.
- Add Dim selected display now and Dim all guarded displays now to the live tray and Cairo-Dock menus. Respect brightness scope, monitor settings and app exemptions; interaction or Restore Brightness clears manual dimming.
- Put Care for your OLED on its own subtitle line.

## 1.0.3 — 2026-10-19

- Attach the existing live tray menu to Cairo-Dock, with independent Start/Pause labels for movement and brightness.
- Grey out movement and brightness actions while their guard is paused, retaining controller safety checks.
- Reconnect after dock/launcher reloads and remove duplicate fixed desktop-entry actions.
- Isolate optional dock IPC from the dashboard process and detach on quit.

## 1.0.2 — 2026-10-19

- About now checks GitHub for newer stable releases when requested.
- Offer confirmed Download and upgrade with bounded HTTPS downloads, SHA-256 verification and RPM identity/runtime checks.
- Request administrator authorization through DNF after safely closing OWG; reopen paused with preferences retained.
- Report network, validation and installation failures distinctly, and reopen after cancelled authorization.

## 1.0.1 — 2026-10-19

- Add nine desktop-entry actions for Cairo-Dock and compatible launchers.
- Add independent pause-movement and pause-brightness CLI commands routed to the existing controller.
- Rename the tray Restore item to Restore previous position.
- Make dock/CLI Move Now use the display selected in Overview when available.

## 1.0.0 — 2026-10-18

First public release of OLED Window Guard for KDE Plasma.

- Guarded Shift, Swap and layout-group movement with previews, countdown warnings, grace-period interaction cancellation and verified Restore.
- Ordered multi-window moves, partial-failure reporting and bounded rounding adjustments for tightly arranged windows.
- Independent movement and brightness guarding, display selections, per-display settings and application exemptions.
- Inactive-window and monitor dimming with delays, fades, desktop-click behavior and Restore brightness.
- Optional login/minimized startup and resume after unlock, idle timeout or suspend; fresh startup remains paused.
- Continued guarding on surviving displays after monitor disconnection, with unique monitor identity migration across connectors.
- Movement and brightness status lights, updated help text and package installation documentation.
- Fedora 44 x86_64 RPM for KWin 6.7.5 and Qt 6.11.2, with corresponding source.
