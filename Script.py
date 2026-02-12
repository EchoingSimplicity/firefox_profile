import tempfile, subprocess, os, shutil

def launch_shopping_firefox():
    profile_dir = tempfile.mkdtemp(prefix="shopping-profile-")

    user_js = os.path.join(profile_dir, "user.js")
    with open(user_js, "w") as f:
        f.write(
            'user_pref("privacy.resistFingerprinting", true);\n'
            'user_pref("privacy.trackingprotection.enabled", true);\n'
            'user_pref("network.cookie.cookieBehavior", 1);\n'
            'user_pref("privacy.clearOnShutdown.cookies", true);\n'
            'user_pref("privacy.clearOnShutdown.history", true);\n'
            'user_pref("signon.rememberSignons", false);\n'
            'user_pref("browser.shell.checkDefaultBrowser", false);\n'
        )

    firefox = shutil.which("firefox")
    if not firefox:
        raise RuntimeError("Firefox not found on PATH")

    cmd = [
        firefox,
        "-new-instance",
        "-profile",
        profile_dir,
    ]

    subprocess.Popen(
        cmd,
        creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP,
        close_fds=True
    )

    print("Launching Firefox:", cmd)
    input("Press Enter to exit...")

launch_shopping_firefox()