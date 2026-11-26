#Requires AutoHotkey v2.0
#SingleInstance Force
#MaxThreadsPerHotkey 1

; Paired with the enclosed CIRCUITPY/code.py.
; USB at the back. These are Ctrl+Alt+Shift+F1 through F12.
; Actions occur when you release the button, preventing repeated launches.
^!+F1::Handle("chrome", "F1")
^!+F2::Handle("discord", "F2")
^!+F3::Handle("steam", "F3")
^!+F4::Handle("obs", "F4")
^!+F5::Handle("chatgpt", "F5")
^!+F6::Handle("explorer", "F6")
^!+F7::Handle("youtube", "F7")
^!+F8::Handle("taskmanager", "F8")
^!+F9::Handle("unused", "F9")
^!+F10::Handle("unused", "F10")
^!+F11::Handle("unused", "F11")
^!+F12::Handle("unused", "F12")

Handle(action, key) {
    KeyWait(key)
    ; Give the same USB report time to release Ctrl, Alt and Shift.
    Sleep(50)
    try {
        switch action {
            case "chrome": LaunchChrome()
            case "discord": LaunchDiscord()
            case "steam": LaunchSteam()
            case "obs": LaunchOBS()
            case "chatgpt": LaunchChatGPT()
            case "explorer": Run(Q(A_WinDir "\explorer.exe"))
            case "youtube": LaunchChrome("https://www.youtube.com/")
            case "taskmanager": LaunchTaskManager()
            case "unused": return
        }
    } catch as err {
        MsgBox("Could not open " action ".`n`n" err.Message
            . "`n`nIf a saved app path has changed, delete its entry in launcher.ini and try again.",
            "Macropad launcher", "Icon!")
    }
}

Q(text) {
    return '"' text '"'
}

ActivateExisting(exe) {
    hwnd := WinExist("ahk_exe " exe)
    if !hwnd
        return false
    if WinGetMinMax("ahk_id " hwnd) = -1
        WinRestore("ahk_id " hwnd)
    WinActivate("ahk_id " hwnd)
    return true
}

RegistryPath(key, value := "") {
    try {
        return RegRead(key, value)
    } catch {
        return ""
    }
}

ResolveApp(name, candidates) {
    ini := A_ScriptDir "\launcher.ini"
    saved := IniRead(ini, name, "Path", "")
    if saved != "" && FileExist(saved)
        return saved
    for path in candidates {
        if path != "" && FileExist(path)
            return path
    }
    path := FileSelect(1, , "Locate " name " executable or Windows shortcut",
        "Programs (*.exe; *.lnk)")
    if path = ""
        return ""
    ; Remember manually chosen paths beside this script.
    try {
        IniWrite(path, ini, name, "Path")
    } catch {
        MsgBox("The app can open, but this folder cannot save its path. "
            . "Keep the launcher in a writable folder such as Documents.",
            "Macropad launcher")
    }
    return path
}

LaunchPath(path, arguments := "") {
    if path = ""
        return
    SplitPath(path, , &folder)
    command := Q(path)
    if arguments != ""
        command .= " " arguments
    ; OBS needs this to be the directory containing obs64.exe.
    Run(command, folder)
}

LaunchChrome(url := "") {
    if url = "" && ActivateExisting("chrome.exe")
        return
    localDir := EnvGet("LOCALAPPDATA")
    chrome := ResolveApp("Chrome", [
        RegistryPath("HKCU\Software\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe"),
        RegistryPath("HKLM\Software\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe"),
        A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
        EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe",
        localDir "\Google\Chrome\Application\chrome.exe"
    ])
    if url != ""
        LaunchPath(chrome, "--new-tab " Q(url))
    else
        LaunchPath(chrome)
}

LaunchDiscord() {
    if ActivateExisting("Discord.exe")
        return
    localDir := EnvGet("LOCALAPPDATA")
    discord := ResolveApp("Discord", [
        localDir "\Discord\Update.exe",
        localDir "\Programs\Discord\Discord.exe"
    ])
    if discord = ""
        return
    SplitPath(discord, &filename)
    LaunchPath(discord, StrLower(filename) = "update.exe"
        ? "--processStart Discord.exe" : "")
}

LaunchSteam() {
    if ActivateExisting("steam.exe")
        return
    steam := ResolveApp("Steam", [
        RegistryPath("HKCU\Software\Valve\Steam", "SteamExe"),
        EnvGet("ProgramFiles(x86)") "\Steam\steam.exe",
        A_ProgramFiles "\Steam\steam.exe"
    ])
    LaunchPath(steam)
}

LaunchOBS() {
    if ActivateExisting("obs64.exe")
        return
    obs := ResolveApp("OBS", [
        A_ProgramFiles "\obs-studio\bin\64bit\obs64.exe",
        EnvGet("LOCALAPPDATA") "\Programs\obs-studio\bin\64bit\obs64.exe",
        EnvGet("ProgramFiles(x86)") "\obs-studio\bin\64bit\obs64.exe"
    ])
    LaunchPath(obs)
}

LaunchChatGPT() {
    if ActivateExisting("ChatGPT.exe")
        return
    ; Discover the installed Windows app without assuming a Store package ID.
    try {
        folder := ComObject("Shell.Application").NameSpace("shell:AppsFolder")
        for app in folder.Items {
            if StrLower(app.Name) = "chatgpt" {
                Run(Q(A_WinDir "\explorer.exe") " " Q("shell:AppsFolder\" app.Path))
                return
            }
        }
    } catch {
        ; No accessible desktop-app entry: use the ChatGPT website in Chrome.
    }
    LaunchChrome("https://chatgpt.com/")
}

LaunchTaskManager() {
    if ActivateExisting("Taskmgr.exe")
        return
    Run(Q(A_WinDir "\System32\Taskmgr.exe"))
}
