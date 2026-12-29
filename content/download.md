+++
title = "Download WriteThen"
description = "WriteThen in the browser and as an application for the Mac, Windows and Linux."
template = "download.html"

[extra]
lede = "WriteThen is still at an early stage, so keep copies of documents you care about. From the Microsoft Store it keeps itself up to date; on the Mac and on Linux you can update it from the computer itself."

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
links = [{ name = "Download for Windows", url = "https://get.microsoft.com/installer/download/9P1SCS33Z9HW" }, { name = "Microsoft Store", url = "https://apps.microsoft.com/detail/9P1SCS33Z9HW?hl=en-US" }, { name = "Without the Store (.exe)", file = "WriteThen-windows-x64-setup.exe" }, { name = "Without installing (.zip)", file = "WriteThen-windows-x64.zip" }]
text = "The download is a small installer made by Microsoft. Open it: it gets WriteThen from the Microsoft Store, free and without a warning from Windows, and then starts it. You need no Microsoft account, and new versions come by themselves. On Windows 10 that takes version 2004 or later. You can also get WriteThen in the Store itself. Do you have it from our own installer? Install it this way, and then remove the older one in the settings of Windows. Your documents, your preferences and the words you taught it stay."
updates = "You can also do without the Store. Our own installer needs no administrator, but it isn’t signed, so Edge and Windows warn you. In Edge’s list *Downloads*, click on the three dots at the file and choose *Keep*, then the arrow beside *Delete* and *Keep anyway*. In the blue window *Windows protected your PC*, choose *More info* and then *Run anyway*. For a newer version, download that installer here again."
tested = "WriteThen is tested automatically on Windows Server 2025, and has been tried on Windows 11, on a computer with an ARM processor. It has not yet been tried on an ordinary PC with Windows 10 or 11."
privacy = "WriteThen collects nothing about you. What it keeps on your computer, and what Windows itself may send to Microsoft, is in its [privacy statement](https://github.com/Oele/writethen/blob/main/docs/privacy.md)."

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
