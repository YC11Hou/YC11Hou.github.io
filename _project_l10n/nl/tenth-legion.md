---
lang: nl
project: tenth-legion
title: "Tenth Legion: één commandant en de agents die hij leidt"
source_hash: 7c2618dc84a3
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Wat ik heb gebouwd · klik op een kaart</p>
  <ol>
    <li><a href="#command"><strong>Hij voert het bevel</strong><span>Eén bericht erin, afgerond werk eruit</span></a></li>
    <li><a href="#initiative"><strong>Hij neemt het initiatief</strong><span>Bewaakt elke bron, werkt terwijl jij rust</span></a></li>
    <li><a href="#learn"><strong>Hij leert hoe jij werkt</strong><span>Elke correctie wordt een vast bevel</span></a></li>
  </ol>
</nav>

## Overzicht

Elke agent is een Claude Code-sessie. Het werk verdelen, controleren, riskante acties tegenhouden, de planning, het geheugen en de apps zijn wat dit project toevoegt.

{% include svg_figure.liquid name="tenth_legion_team" caption="Eén bevel, drie agents tegelijk. Elk werkt in zijn eigen projectmap; de commandant beoordeelt elk resultaat aan de hand van een checklist, stuurt terug wat tekortschiet, plant opnieuw en rapporteert." %}

## 1. Hij voert het bevel {#command}

Je praat met de commandant en met niemand anders. Hij regelt beide kanten van het werk.

**Overdracht.** Beschrijf wat je wilt, zo ruw als je wilt. De commandant bepaalt bij welk project het hoort en zet in die map een agent aan het werk. Je zoekt nooit naar de map en schrijft nooit een prompt. Elke agent krijgt dezelfde opdracht in vijf delen:

| Deel | Wat erin staat |
| --- | --- |
| Verzoek | Wat je hebt gevraagd, in je eigen woorden |
| Achtergrond | Wat ertoe leidde, uit het gesprek gehaald |
| Probleem | Wat er nu mis is of ontbreekt |
| Doel | Wat waar moet zijn als het werk klaar is |
| Regels | De vaste regels waar elke agent zich aan houdt |

**Toezicht.** De commandant houdt van elke agent een actueel overzicht bij en controleert elk resultaat aan de hand van een checklist die vooraf is geschreven. Hij oordeelt op bewijs: bestanden, uitvoer van opdrachten, schermafbeeldingen. Wat tekortschiet, gaat terug met de hiaten benoemd, en een afgebroken klus wordt weer opgepakt. Zo blijft lang werk op koers.

Geheugen, swap en belasting bepalen hoeveel agents tegelijk draaien, zodat de Mac van jou blijft. Versturen, annuleren, afwijzen en force-pushen stoppen bij een poort die controleert of jij het hebt bevolen.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Eén bericht wordt twee taken in twee projecten, met een paneel dat elke agent toont" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Eén bericht wordt twee taken in twee projecten, met een paneel dat elke agent toont" loading="lazy">
  <figcaption>Eén bericht wordt twee taken in twee projecten. Het paneel toont elke agent, zijn checklist en wat op jou wacht. Echte interface, demogegevens.</figcaption>
</figure>

<span id="watch"></span>

## 2. Hij neemt het initiatief {#initiative}

**Hij blijft op de hoogte.** Nieuwe e-mails, sms'en en iMessages worden binnen ongeveer een minuut gelezen. Elk uur, buiten de stille uren, gaat een volledige ronde langs mail, berichten en herinneringen. Verbind meer bronnen via MCP, zet ze in de dagelijkse controle en ze draaien mee in dezelfde ronde. Je krijgt ongevraagd de conclusie, de deadline in je eigen tijdzone en de volgende stap.

**Hij vindt werk dat de moeite waard is.** Als je weg bent en de Mac ruimte over heeft, gebruikt hij wat hij heeft geleerd om iets te kiezen dat voor jou waardevol is, werkt eraan en zet het resultaat in je ochtendrapport. Dit werk blijft in één afgesloten map: hij verstuurt niets en geeft niets uit.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Een chat waarin de commandant begint met een ochtendrapport, een dringende e-mail en een voltooide taak" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Een chat waarin de commandant begint met een ochtendrapport, een dringende e-mail en een voltooide taak" loading="lazy">
  <figcaption>Een dag in één chat: het ochtendrapport, een e-mail die niet kan wachten en een voltooide taak, telkens op initiatief van de commandant. Echte interface, demogegevens.</figcaption>
</figure>

## 3. Hij leert hoe jij werkt {#learn}

Hij groeit op twee manieren: geheugen en zelfontwikkeling.

- **Geheugen** is wat hij weet: je voorkeuren, de feiten die ertoe doen, eerder werk en de conclusies ervan. Elk gesprek, elk apparaat en elke agent deelt het.
- **Zelfontwikkeling** is hoe hij werkt: hij verbetert zijn eigen werkwijzen, controles en code, en een wijziging gaat pas in als de tests slagen.

**Elke correctie die je geeft, wordt een les.** Hij herkent de correctie vanzelf, schrijft op wat er misging, waarom, en wat er voortaan moet gebeuren, en beslist dan waar de les thuishoort: iets om te onthouden gaat naar het geheugen, iets om anders te doen gaat naar de zelfontwikkeling. Je zou het geen twee keer hoeven te zeggen.

Je kunt elk item lezen, wijzigen of uitschakelen. Agents werken in de projecten die je al hebt, met je eigen apps en MCP-servers. Bevelen kunnen komen via het web, de iPhone-app, de Mac-app, Discord, Telegram of spraak, en ze delen allemaal één geheugen.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Vaste bevelen geleerd uit correcties, elk met datum en bereik" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Vaste bevelen geleerd uit correcties, elk met datum en bereik" loading="lazy">
  <figcaption>Vaste bevelen geleerd uit correcties, elk met datum en waar ze gelden. Echte interface, demogegevens.</figcaption>
</figure>
