# Windows launcher setup

1. Install AutoHotkey **v2** from https://www.autohotkey.com/.
2. Extract this project to a permanent writable folder, such as Documents.
3. Copy `firmware/launcher/code.py` onto CIRCUITPY as `code.py`.
4. Exit older macropad scripts using their H tray icons. Keeping two scripts with identical hotkeys can cause conflicts.
5. Run `windows/macropad_launcher.ahk` by double-clicking it.
6. Test File Explorer with the middle key in the second row. On a normal keyboard, Ctrl+Alt+Shift+F6 triggers the same action and helps separate Windows-script issues from keypad issues.

The launcher waits for the function key to be released before opening an app, preventing a held key from repeatedly opening windows.

## Apps outside common installation locations

A file picker appears when Chrome, Discord, Steam or OBS is not found. Choose an installed executable or `.lnk` shortcut; cancel to stop. Selections are saved in `windows/launcher.ini`, which is machine-specific and should not be committed to GitHub.

For Discord, selecting `%LOCALAPPDATA%\Discord\Update.exe` is supported; the launcher adds `--processStart Discord.exe`. Selecting `Discord.exe` directly also works.

For OBS, select `obs64.exe`. The script sets the working directory to the executable's folder, as required for automated OBS launches.

ChatGPT first checks for a running window, then discovers an installed app through the Windows Apps folder. It uses the ChatGPT website in Chrome as fallback. Store-app discovery and actual launch paths must be tested on the target PC.

## Start on sign-in

- Press Windows+R and run `shell:startup`.
- Remove the shortcut for an older macropad script, if present.
- Put a shortcut to the new `macropad_launcher.ahk` in this folder.
- Keep the original script/folder at the same location.

No elevation or registry modification is required by this setup. To stop automatic launching, remove that startup shortcut.

## References

- [AutoHotkey Run](https://www.autohotkey.com/docs/v2/lib/Run.htm)
- [AutoHotkey KeyWait](https://www.autohotkey.com/docs/v2/lib/KeyWait.htm)
- [OBS launch parameters and working directory](https://obsproject.com/kb/launch-parameters)
- [Microsoft startup applications](https://support.microsoft.com/en-us/windows/experience/startup-boot/configure-startup-applications-in-windows)
