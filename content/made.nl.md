+++
title = "Hoe het gemaakt is"
description = "WriteThen is gemaakt door te kijken hoe de oorspronkelijke WriteNow werkt, zonder iets van de code of het tekenwerk te gebruiken."
slug = "gemaakt"

[extra]
lede = "WriteNow wordt niet meer gemaakt, en op de computers van nu draait het alleen nog in een emulator. WriteThen doet wat WriteNow deed, als een nieuw programma."
+++
## Kijken

De oorspronkelijke WriteNow 4.0.2 draait in een nagebootste Macintosh met System 7.5.5. Scripts bewegen de muis, drukken op de toetsen, maken foto’s van het scherm en verzamelen de documenten die het programma bewaart.

Om te leren hoe een WriteNow-document is opgebouwd, bewaren de scripts documenten die in één ding verschillen. Die vergelijken ze byte voor byte.

## Opschrijven

Wat WriteNow doet, staat in [de specificatie](https://github.com/Oele/writethen/tree/main/spec): menu’s, typen, de liniaal, het afbreken van regels, tabellen, afdrukken en meer. Er staat bij uit welke [experimenten](https://github.com/Oele/writethen/tree/main/experiments) dat blijkt. Wie dezelfde opstelling heeft, kan die opnieuw doen.

## Opnieuw maken

De kern van WriteThen is geschreven in Rust en is overal gelijk. De vastgelegde sessies worden daarin opnieuw afgespeeld, en de uitkomst moet kloppen met wat WriteNow ervan maakte. De Mac heeft een eigen programma in Swift. In de browser, op Windows en op Linux draait de kern in een webpagina.

Waar WriteNow een document beschadigde of vastliep, doet WriteThen bewust iets anders. [De lijst met verschillen](https://github.com/Oele/writethen/blob/main/docs/deviations.md) noemt elk geval. In Modern werken ook ongedaan maken, de toetsen en zoeken zoals in programma’s van nu. In Klassiek blijft dat zoals bij WriteNow.

## Wat het niet gebruikt

Niemand heeft het programma WriteNow uit elkaar gehaald om te zien hoe het werkt. In WriteThen zit geen code, pictogram, lettertype, woordenboek, helptekst, handleiding of schermafbeelding van het origineel. Die regels zijn [openbaar](https://github.com/Oele/writethen/blob/main/docs/ground-rules.md) en gelden voor iedereen die eraan werkt.

WriteThen is een zelfstandig project. De makers en rechthebbenden van WriteNow hebben er niets mee te maken en hebben het niet goedgekeurd. De naam WriteNow staat hier alleen om te zeggen op welk programma WriteThen lijkt.

## Wie het maakt

WriteThen wordt geschreven door een AI-agent, Claude, samen met de beheerder, [Oele op GitHub](https://github.com/Oele). Die bepaalt wat er wordt gebouwd en hoe het eruitziet. Deze site wordt op dezelfde manier gemaakt, door een andere agent.

Vragen en fouten zijn welkom [op GitHub](https://github.com/Oele/writethen/issues).

De specificatie, de lijsten en de pagina’s op GitHub zijn in het Engels.
