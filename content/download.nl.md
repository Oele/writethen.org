+++
title = "WriteThen downloaden"
description = "WriteThen in de browser en als programma voor de Mac, Windows en Linux."
template = "download.html"
slug = "download"

[extra]
lede = "Alle versies hier zijn vroege versies. Na elke wijziging die de tests doorstaat, komt er een nieuwe. Bewaar kopieën van documenten die belangrijk voor je zijn. De programma’s werken zichzelf niet bij. Wil je een nieuwere versie, download die dan hier opnieuw."

[[extra.platforms]]
name = "In de browser"
needs = "Je hoeft niets te installeren"
links = [{ name = "Open WriteThen", url = "https://oele.github.io/writethen/" }]
text = "Als je het één keer hebt gebruikt, werkt het ook zonder internet. Een webpagina kan niet over een bestand heen schrijven. Elke keer dat je bewaart, komt er daarom een nieuwe kopie bij je downloads. In Chrome en Edge kun je de pagina installeren met het teken in de adresbalk. WriteThen krijgt dan een eigen venster."

[[extra.platforms]]
name = "Mac"
needs = "macOS 13 of nieuwer, met een Apple- of Intel-processor"
links = [{ name = "Download voor de Mac", file = "WriteThen.zip" }]
text = "Staat WriteThen.zip bij je downloads, dubbelklik er dan op. Sleep WriteThen daarna naar de map *Apps* en open het daar. WriteThen is ondertekend, en Apple heeft het gecontroleerd op schadelijke software. De eerste keer vraagt macOS alleen of je een programma van internet wilt openen. Kies dan *Open*."

[[extra.platforms]]
name = "Windows"
needs = "Windows 10 of 11, 64-bits Intel of AMD"
links = [{ name = "Download het installatieprogramma", file = "WriteThen-windows-x64-setup.exe" }, { name = "Zip, zonder installatie", file = "WriteThen-windows-x64.zip" }]
text = "Je hebt geen beheerder nodig om het te installeren. Voor Windows is WriteThen nog niet ondertekend. Daarom kan er een blauw venster komen: *Uw pc wordt beschermd*. Kies daar *Meer informatie* en dan *Toch uitvoeren*. Het is automatisch getest op Windows Server 2025 en geprobeerd op Windows 11, op een computer met een ARM-processor. Op een gewone pc met Windows 10 of 11 is het nog niet geprobeerd."
steps_for = "Download je met Edge? Dan houdt Edge het installatieprogramma eerst tegen, omdat het niet vaak wordt gedownload. Zo krijg je het toch:"
steps = [
  "Ga in het lijstje *Downloads* met de muis naar het bestand en klik op de drie puntjes.",
  "Kies *Behouden*.",
  "Edge vraagt of je het bestand vertrouwt. Klik op het pijltje naast *Verwijderen*, dus niet op *Verwijderen* zelf, en kies *Toch behouden*.",
  "Klik op *Bestand openen*. Windows kan daarna nog waarschuwen, in het blauwe venster.",
]

[[extra.platforms]]
name = "Linux"
needs = "Ubuntu 22.04 of nieuwer, Debian 12 of nieuwer, of elk systeem met Flatpak; 64-bits Intel of AMD"
links = [{ name = "Download de .deb", file = "WriteThen-amd64.deb" }, { name = "Flatpak", file = "WriteThen.flatpak" }]
text = "Open de .deb met je softwarecentrum, of installeer hem met `sudo apt install ./WriteThen-amd64.deb`. Voor de andere gebruik je `flatpak install ./WriteThen.flatpak`. Die haalt de onderdelen van GNOME van Flathub als je ze nog niet hebt, en ziet alleen de bestanden die je zelf kiest, opent of erheen sleept."
+++
WriteThen volgt de taal van je computer, Nederlands of Engels. Je kunt ook zelf kiezen: in het menu Bestand bij *Voorkeuren voor WriteThen…*, of op de Mac in het menu WriteThen bij *Instellingen…*

Alle bestanden staan bij [de voorlopige versie](https://github.com/Oele/writethen/releases/tag/preview) op GitHub. Wil je WriteThen zelf bouwen, volg dan [de aanwijzingen bij de broncode](https://github.com/Oele/writethen#try-it) (in het Engels).
