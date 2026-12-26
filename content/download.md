+++
title = "Download WriteThen"
description = "WriteThen in the browser and as an application for the Mac, Windows and Linux."
template = "download.html"

[extra]
lede = "Every version here is an early one, made anew after each change that passes the tests. Keep copies of documents you care about. The applications do not update themselves: for a newer version, download it here again."

[[extra.platforms]]
name = "In the browser"
needs = "Nothing to install"
links = [{ name = "Open WriteThen", url = "https://oele.github.io/writethen/" }]
text = "It also works without a network once you have used it. A page cannot write over a file, so each Save gives you a new copy among your downloads. In Chrome and Edge you can install the page with the sign in the address bar; it then has a window of its own."

[[extra.platforms]]
name = "Mac"
needs = "macOS 13 or later, on Apple or Intel processors"
links = [{ name = "Download for Mac", file = "WriteThen.zip" }]
text = "If you find WriteThen.zip among your downloads, double-click it. Then drag WriteThen to your *Applications* folder and open it there. WriteThen is signed, and Apple has checked it for harmful software. The first time, macOS only asks whether you want to open a program from the internet: choose *Open*."

[[extra.platforms]]
name = "Windows"
needs = "Windows 10 or 11, 64-bit Intel or AMD"
links = [{ name = "Download the installer", file = "WriteThen-windows-x64-setup.exe" }, { name = "Zip, no installation", file = "WriteThen-windows-x64.zip" }]
text = "The installer needs no administrator. WriteThen is not signed for Windows, which therefore warns you the first time: choose *More info*, then *Run anyway*. Edge may hold the installer back before that, because few people have downloaded it: point at the file in its list of downloads, and use the three dots to keep it. WriteThen is tested automatically on Windows Server 2025, and has been tried on Windows 11, on a computer with an ARM processor. It has not yet been tried on an ordinary PC with Windows 10 or 11."

[[extra.platforms]]
name = "Linux"
needs = "Ubuntu 22.04 or later, Debian 12 or later, or any system with Flatpak; 64-bit Intel or AMD"
links = [{ name = "Download the .deb", file = "WriteThen-amd64.deb" }, { name = "Flatpak", file = "WriteThen.flatpak" }]
text = "Open the .deb with your software centre, or install it with `sudo apt install ./WriteThen-amd64.deb`. For the other, use `flatpak install ./WriteThen.flatpak`; that one gets GNOME’s libraries from Flathub if they are not there yet, and sees only the files that you choose, open or drop."
+++
WriteThen follows the language of your computer, English or Dutch. You can also choose one yourself, in the File menu under *WriteThen Preferences…*

All files are on [the preview release](https://github.com/Oele/writethen/releases/tag/preview) on GitHub. To build WriteThen yourself, follow [the instructions in the source](https://github.com/Oele/writethen#try-it).
