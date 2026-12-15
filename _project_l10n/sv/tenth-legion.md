---
lang: sv
project: tenth-legion
title: "Tenth Legion: en befälhavare och agenterna den leder"
source_hash: f130f4379b53
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Vad jag har byggt · klicka på ett kort</p>
  <ol>
    <li><a href="#watch"><strong>Den håller vakt</strong><span>Läser det som kommer in och talar först</span></a></li>
    <li><a href="#command"><strong>Den för befälet</strong><span>Skickar agenter, bedömer, planerar om</span></a></li>
    <li><a href="#learn"><strong>Den lär sig ditt sätt</strong><span>Varje rättelse blir en stående order</span></a></li>
  </ol>
</nav>

## Översikt

**You give the order. The legion gets it done.** Tenth Legion är en befälhavare och agenterna den leder. Befälhavaren är en tjänst som alltid är i tjänst på en Mac. Den bevakar det som kommer in, planerar arbetet, skickar ut agenterna, bedömer vad de kommer tillbaka med och planerar om, tills ordern är utförd eller den behöver dig. Befälhavaren och varje agent är Claude Code-sessioner; dirigeringen, kontrollen, spärrarna, schemaläggningen och minnet runt dem, samt apparna, är vad projektet tillför.

{% include svg_figure.liquid name="tenth_legion_team" caption="En order, tre agenter samtidigt. Var och en arbetar i sin egen projektmapp; befälhavaren bedömer varje resultat mot en checklista, skickar tillbaka det som brister, planerar om och rapporterar." %}

## 1. Den håller vakt {#watch}

Befälhavaren väntar inte på att ett fönster öppnas. Nya mejl, sms och iMessage läses inom ungefär en minut. Nyhetsbrev, reklam och koder sållas bort; för resten får du slutsatsen, tidsfristen i din egen tidszon och nästa steg.

En morgonrapport säger vad som är värt din tid, vad som förfaller och vad agenterna gjorde under natten. Svar skrivs när du ber om det och skickas bara på din order.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="En chatt där befälhavaren inleder med en morgonrapport, ett brådskande mejl och en slutförd uppgift" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="En chatt där befälhavaren inleder med en morgonrapport, ett brådskande mejl och en slutförd uppgift" loading="lazy">
  <figcaption>En dag i en enda chatt: morgonrapporten, ett mejl som inte kan vänta och en slutförd uppgift, varje gång på befälhavarens initiativ. Verkligt gränssnitt, demodata.</figcaption>
</figure>

## 2. Den för befälet {#command}

Innan arbetet börjar blir ordern en checklista för godkännande. Varje agent arbetar i den projektmapp uppgiften hör till, enligt mappens egna instruktioner, och oberoende uppgifter körs samtidigt. Resultat bedöms på bevis: filer, kommandoutdata, skärmbilder som visar det färdiga läget. Det som brister går tillbaka med luckorna namngivna. Efter fyra planer utan framsteg stannar befälhavaren och berättar vad den har prövat.

Minne, swap och belastning avgör hur många agenter som körs samtidigt, så att datorn förblir din att använda. Att skicka, avboka, avböja och force-pusha stannar vid en spärr som kontrollerar att du har gett ordern.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Ett meddelande blir två uppgifter i två projekt, med en panel som listar varje agent" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Ett meddelande blir två uppgifter i två projekt, med en panel som listar varje agent" loading="lazy">
  <figcaption>Ett meddelande blir två uppgifter i två projekt. Panelen visar varje agent, dess checklista och vad som väntar på dig. Verkligt gränssnitt, demodata.</figcaption>
</figure>

## 3. Den lär sig ditt sätt {#learn}

En rättelse säger du en gång. Den sparas med datum och följs sedan av befälhavaren och varje agent; du kan läsa, ändra och ta bort var och en. Agenterna arbetar i de projekt du redan har, med de appar och MCP-servrar du redan använder. Order kommer från en webbsida, en iPhone-app, en Mac-app, Discord, Telegram eller rösten, i en enda konversation med ett enda minne.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Stående order som lärts av rättelser, var och en med datum och omfattning" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Stående order som lärts av rättelser, var och en med datum och omfattning" loading="lazy">
  <figcaption>Stående order som lärts av rättelser, var och en med datum och var den gäller. Verkligt gränssnitt, demodata.</figcaption>
</figure>
