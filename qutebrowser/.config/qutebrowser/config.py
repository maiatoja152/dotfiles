import os
from urllib.request import urlopen
import subprocess
from pathlib import Path


config.load_autoconfig(False)


def enable_catppuccin_theme(theme_type: str) -> None:
    if not os.path.exists(config.configdir / "catppuccin.py"):
        theme = "https://raw.githubusercontent.com/catppuccin/qutebrowser/main/setup.py"
        with urlopen(theme) as theme_html:
            with open(config.configdir / "catppuccin.py", "a") as file:
                file.writelines(theme_html.read().decode("utf-8"))

    if os.path.exists(config.configdir / "catppuccin.py"):
        import catppuccin
        catppuccin.setup(c, theme_type, True)


def is_dark_theme_enabled() -> bool:
    """Get whether dark theme is enabled. Note this only works on Linux"""
    completed_process = subprocess.run(
        [
            "dbus-send",
            "--session",
            "--print-reply=literal",
            "--dest=org.freedesktop.portal.Desktop",
            "/org/freedesktop/portal/desktop",
            "org.freedesktop.portal.Settings.Read",
            "string:org.freedesktop.appearance",
            "string:color-scheme"
        ],
        capture_output=True,
        check=True,
        text=True,
    )
    return completed_process.stdout.strip()[-1] == "1"


if (is_dark_theme_enabled()):
    c.colors.webpage.preferred_color_scheme = "dark"
    c.colors.webpage.darkmode.enabled = True
    enable_catppuccin_theme("mocha")
else:
    c.colors.webpage.preferred_color_scheme = "light"
    enable_catppuccin_theme("latte")

c.auto_save.session = True

terminal = os.environ["TERMINAL"]
c.editor.command = [terminal, "nvim", "{file}"]
c.tabs.position = "left"
c.tabs.show = "switching"
c.tabs.show_switching_delay = 1000
c.tabs.last_close = "default-page"
c.content.blocking.enabled = True
# For Enthium keyboard layout
c.hints.chars = "ciaehtns"
c.tabs.select_on_remove = "prev"
c.tabs.width = 200
default_page = "qute://help"
c.url.default_page = default_page
c.url.start_pages = default_page

c.url.searchengines = { 
    "DEFAULT": "https://www.google.com/search?q={}",
    "'nix-package": "https://search.nixos.org/packages?query={}",
    "'nix-option": "https://search.nixos.org/options?query={}",
    "'wikipedia": "https://en.wikipedia.org/w/index.php?search={}",
    "'github": "https://github.com/search?q={}&type=repositories",
    "'youtube": "https://www.youtube.com/results?search_query={}",
}
c.completion.open_categories = [
    "searchengines", "quickmarks", "bookmarks", "history",
]

stylesheets_dir = config.configdir / "user_stylesheets"
c.content.user_stylesheets = [
    str(p.resolve()) for p in Path(stylesheets_dir).iterdir()
]

c.fileselect.handler = "external"
yazi_command = [terminal, "yazi", "--chooser-file", "{}"]
c.fileselect.folder.command = yazi_command
c.fileselect.multiple_files.command = yazi_command
c.fileselect.single_file.command = yazi_command

config.unbind("M", mode="normal")
config.unbind("m", mode="normal")
config.bind("m", "mode-enter set_mark")

config.unbind("`", mode="normal")
config.bind("`", "mode-enter jump_mark")

config.unbind("d", mode="normal")
config.bind("d", "quickmark-save")
config.bind("D", "bookmark-add")
config.bind("W", "tab-close")

config.bind("e", "tab-select")
config.bind("<space>p", "tab-pin")

config.unbind("<Ctrl-p>", mode="command")
config.bind("<Ctrl-p>", "completion-item-focus prev", mode="command")
config.unbind("<Ctrl-n>", mode="command")
config.bind("<Ctrl-n>", "completion-item-focus next", mode="command")

config.bind("<Ctrl-Escape>", "fake-key <Escape>", mode="insert")

config.bind("ya", ':yank inline "<a href="{url:yank}">{title}</a>"')
