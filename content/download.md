+++
title = "Download WriteThen"
description = "WriteThen in the browser and as an application for the Mac, Windows and Linux."
template = "download.html"

[extra]
lede = "WriteThen is still at an early stage, so keep copies of documents you care about. On the Mac and on Linux it can be kept up to date from the computer itself. For Windows, download a newer version here."

[[extra.platforms]]
name = "In the browser"
needs = "Nothing to install"
links = [{ name = "Open WriteThen", url = "https://oele.github.io/writethen/" }]
text = "It also works without a network once you have used it. In Chrome and Edge, Save writes your document to its own file; the browser first asks whether WriteThen may change a file that you opened. In Safari and Firefox a page may not do that, and each Save gives you a new copy among your downloads. In Chrome and Edge you can also install the page with the sign in the address bar; it then has a window of its own."

[[extra.platforms]]
name = "Mac"
needs = "macOS 13 or later, on Apple or Intel processors"
links = [{ name = "Download for Mac", file = "WriteThen.zip" }]
text = "If you find WriteThen.zip among your downloads, double-click it. Then drag WriteThen to your *Applications* folder and open it there. WriteThen is signed, and Apple has checked it for harmful software. The first time, macOS only asks whether you want to open a program from the internet: choose *Open*."
updates = "Once a day, WriteThen looks on GitHub for a new version. It tells you what is new, and installs it only if you choose to. GitHub sees your IP address then, as any website does, but learns nothing about you or your documents from WriteThen. To switch this off, choose *WriteThen ▸ Settings…* and clear *Look for a new version once a day*."

[[extra.platforms]]
name = "Windows"
needs = "Windows 10 or 11, 64-bit Intel or AMD"
links = [{ name = "Download the installer", file = "WriteThen-windows-x64-setup.exe" }, { name = "Zip, no installation", file = "WriteThen-windows-x64.zip" }]
text = "The installer needs no administrator. WriteThen is not signed for Windows, so a blue window may come up: *Windows protected your PC*. Choose *More info* there, then *Run anyway*. WriteThen is tested automatically on Windows Server 2025, and has been tried on Windows 11, on a computer with an ARM processor. It has not yet been tried on an ordinary PC with Windows 10 or 11."
updates = "For a newer version, download the installer here again. WriteThen may stay open while you install it."
privacy = "WriteThen collects nothing about you. What it keeps on your computer, and what Windows itself may send to Microsoft, is in its [privacy statement](https://github.com/Oele/writethen/blob/main/docs/privacy.md)."
steps_for = "Do you download it with Edge? Edge holds the installer back at first, because it isn’t commonly downloaded. To get it all the same:"
steps = [
  "In the list *Downloads*, point at the file with the mouse and click on the three dots.",
  "Choose *Keep*.",
  "Edge asks whether you trust the file. Click on the arrow beside *Delete*, so not on *Delete* itself, and choose *Keep anyway*.",
  "Click on *Open file*. Windows may still warn you after that, in the blue window.",
]

[[extra.platforms]]
name = "Linux"
needs = "Ubuntu 22.04 or later, Debian 12 or later, or any system with Flatpak; 64-bit Intel or AMD"
links = [{ name = "Download the .deb", file = "WriteThen-amd64.deb" }, { name = "Flatpak", url = "https://oele.github.io/writethen/linux/WriteThen.flatpakref" }]
text = "Open the .deb with your software centre, or install it with `sudo apt install ./WriteThen-amd64.deb`. For Flatpak, use `flatpak install https://oele.github.io/writethen/linux/WriteThen.flatpakref`; that one gets GNOME’s libraries from Flathub if they are not there yet, and sees only the files that you choose, open or drop."
updates = "The .deb tells your system where new versions are. They then come with your computer’s ordinary updates, or with those of Flatpak. [How to switch that off](https://github.com/Oele/writethen#new-versions)."
+++
WriteThen follows the language of your computer, English or Dutch. You can also choose one yourself, in the File menu under *WriteThen Preferences…*, or on the Mac in the WriteThen menu under *Settings…*

Did you have WriteThen on a Mac or on Linux before its first official release, build 676? Then download it here once more; newer versions come as described above. If you had the Flatpak, remove it first with `flatpak uninstall org.writethen.WriteThen`. Your settings stay.

The files are also with [the latest release](https://github.com/Oele/writethen/releases/latest) on GitHub. To build WriteThen yourself, follow [the instructions in the source](https://github.com/Oele/writethen#try-it).
