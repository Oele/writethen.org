+++
title = "WriteThen downloaden"
description = "WriteThen in de browser en als programma voor de Mac, Windows en Linux."
template = "download.html"
slug = "download"

[extra]
lede = "WriteThen is nog in een vroeg stadium. Bewaar daarom kopieën van documenten die belangrijk voor je zijn. Uit de Microsoft Store werkt het zichzelf bij. Op de Mac en op Linux kun je het vanaf de computer zelf bijwerken."

[[extra.platforms]]
name = "In de browser"
needs = "Je hoeft niets te installeren"
links = [{ name = "Open WriteThen", url = "https://oele.github.io/writethen/" }]
text = "Als je het één keer hebt gebruikt, werkt het ook zonder internet. In Chrome en Edge bewaart WriteThen je document in zijn eigen bestand. Heb je dat bestand geopend, dan vraagt de browser de eerste keer of WriteThen het mag veranderen. In Safari en Firefox mag een webpagina dat niet. Daar komt er elke keer dat je bewaart een nieuwe kopie bij je downloads. In Chrome en Edge kun je de pagina ook installeren met het teken in de adresbalk. WriteThen krijgt dan een eigen venster."

[[extra.platforms]]
name = "Mac"
needs = "macOS 13 of nieuwer, met een Apple- of Intel-processor"
links = [{ name = "Download voor de Mac", file = "WriteThen.zip" }]
text = "Staat WriteThen.zip bij je downloads, dubbelklik er dan op. Sleep WriteThen daarna naar de map *Apps* en open het daar. WriteThen is ondertekend, en Apple heeft het gecontroleerd op schadelijke software. De eerste keer vraagt macOS alleen of je een programma van internet wilt openen. Kies dan *Open*."
updates = "WriteThen kijkt één keer per dag op GitHub of er een nieuwe versie is. Het vertelt je wat er nieuw is, en installeert die alleen als je daarvoor kiest. GitHub ziet dan je IP-adres, net als elke website, maar krijgt van WriteThen niets te weten over jou of je documenten. Wil je dit niet, kies dan *WriteThen ▸ Instellingen…* en haal het vinkje weg bij *Zoek één keer per dag naar een nieuwe versie*."

[[extra.platforms]]
name = "Windows"
needs = "Windows 10 of 11, 64-bits Intel of AMD"
links = [{ name = "Download voor Windows", url = "https://get.microsoft.com/installer/download/9P1SCS33Z9HW" }, { name = "Microsoft Store", url = "https://apps.microsoft.com/detail/9P1SCS33Z9HW?hl=nl-NL" }, { name = "Zonder de Store (.exe)", file = "WriteThen-windows-x64-setup.exe" }, { name = "Zonder installatie (.zip)", file = "WriteThen-windows-x64.zip" }]
text = "Je downloadt een klein installatieprogramma van Microsoft. Open het. Dan wordt WriteThen uit de Microsoft Store geïnstalleerd, gratis en zonder waarschuwing van Windows, en daarna gaat het vanzelf open. Je hebt geen Microsoft-account nodig, en nieuwe versies komen vanzelf. Op Windows 10 heb je hiervoor versie 2004 of nieuwer nodig. Je kunt WriteThen ook in de Store zelf ophalen. Heb je het al met ons eigen installatieprogramma? Installeer het dan op deze manier en verwijder daarna het oude in de instellingen van Windows. Je documenten, je voorkeuren en de woorden die je WriteThen hebt geleerd, blijven staan."
updates = "Het kan ook zonder de Store. Voor ons eigen installatieprogramma heb je geen beheerder nodig, maar het is niet ondertekend. Daarom waarschuwen Edge en Windows. Klik in het lijstje *Downloads* van Edge op de drie puntjes bij het bestand en kies *Behouden*. Klik dan op het pijltje naast *Verwijderen* en kies *Toch behouden*. Komt het blauwe venster *Uw pc wordt beschermd*, kies dan *Meer informatie* en *Toch uitvoeren*. Wil je een nieuwere versie, download dat installatieprogramma dan hier opnieuw."
tested = "WriteThen is automatisch getest op Windows Server 2025 en geprobeerd op Windows 11, op een computer met een ARM-processor. Op een gewone pc met Windows 10 of 11 is het nog niet geprobeerd."
privacy = "WriteThen verzamelt niets over je. Wat het op je computer bewaart, en wat Windows zelf naar Microsoft kan sturen, staat in de [privacyverklaring](https://github.com/Oele/writethen/blob/main/docs/privacy.md#privacy-in-het-nederlands)."

[[extra.platforms]]
name = "Linux"
needs = "Ubuntu 22.04 of nieuwer, Debian 12 of nieuwer, of elk systeem met Flatpak; 64-bits Intel of AMD"
links = [{ name = "Download de .deb", file = "WriteThen-amd64.deb" }, { name = "Flatpak", url = "https://oele.github.io/writethen/linux/WriteThen.flatpakref" }]
text = "Open de .deb met je softwarecentrum, of installeer hem met `sudo apt install ./WriteThen-amd64.deb`. Voor Flatpak gebruik je `flatpak install https://oele.github.io/writethen/linux/WriteThen.flatpakref`. Die versie haalt de onderdelen van GNOME van Flathub als je ze nog niet hebt, en ziet alleen de bestanden die je zelf kiest, opent of erheen sleept."
updates = "De .deb vertelt je systeem waar nieuwe versies staan. Die komen daarna mee met de gewone updates van je computer, of met die van Flatpak. [Zo zet je dat uit](https://github.com/Oele/writethen#new-versions) (in het Engels)."
+++
WriteThen volgt de taal van je computer, Nederlands of Engels. Je kunt ook zelf kiezen: in het menu Bestand bij *Voorkeuren voor WriteThen…*, of op de Mac in het menu WriteThen bij *Instellingen…*

Had je WriteThen al op een Mac of op Linux vóór de eerste officiële uitgave, build 676? Download het hier dan nog één keer. Nieuwere versies krijg je daarna zoals hierboven staat. Had je de Flatpak, verwijder die dan eerst met `flatpak uninstall org.writethen.WriteThen`. Je instellingen blijven staan.

De bestanden staan ook bij [de nieuwste uitgave](https://github.com/Oele/writethen/releases/latest) op GitHub. Wil je WriteThen zelf bouwen, volg dan [de aanwijzingen bij de broncode](https://github.com/Oele/writethen#try-it) (in het Engels).
