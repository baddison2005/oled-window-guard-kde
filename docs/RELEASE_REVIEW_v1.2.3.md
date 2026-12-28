# v1.2.3 lock and wake recovery

A delayed KWin poll could clear an existing resume request. Separately, expiring the dashboard's controls after 1.5 seconds erased the timestamp used by the three-second recovery watchdog. Both paths could interrupt guarding during display power changes. The original incident had no recovery log to distinguish them.

The controller now retains the last successful heartbeat separately. It requires repeated evidence of silence before replacing a registered adapter, defers that replacement while KDE reports the screen locked, and logs the recovery reason. Missing scripts and confirmed failures still require a saved pause before replacement.

A delayed poll can preserve an existing, opted-in resume request only for the same native observer. Resumption still requires a fresh observation, the original configured displays, a safe active session and the normal input checks. Existing cancellation and write deadlines remain unchanged. No saved setting can arm a fresh controller.

Regression coverage includes separate guard selections, cancellation, idle heartbeat gaps, HDMI output loss and return, and persistent adapter failure. The RPM runtime test stalls a private virtual compositor and checks that its observer identity and settings survive. These tests do not reproduce a physical HDMI power cycle.

The Fedora 44 and 45 builds target Plasma and KWin 6.8.4 with Qt and PySide6 6.11.3 and 6.12.1 respectively.
