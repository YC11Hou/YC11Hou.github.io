---
lang: sv
project: tenth-legion
title: "Tenth Legion: en befälhavare och agenterna den leder"
source_hash: 7c2618dc84a3
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Vad jag har byggt · klicka på ett kort</p>
  <ol>
    <li><a href="#command"><strong>Den för befälet</strong><span>Ett meddelande in, färdigt arbete ut</span></a></li>
    <li><a href="#initiative"><strong>Den tar initiativet</strong><span>Bevakar varje källa, arbetar medan du vilar</span></a></li>
    <li><a href="#learn"><strong>Den lär sig hur du arbetar</strong><span>Varje rättelse blir en stående order</span></a></li>
  </ol>
</nav>

## Översikt

Varje agent är en Claude Code-session. Att fördela arbetet, kontrollera det, stoppa riskabla åtgärder, schemaläggningen, minnet och apparna är vad projektet tillför.

{% include svg_figure.liquid name="tenth_legion_team" caption="En order, tre agenter samtidigt. Var och en arbetar i sin egen projektmapp; befälhavaren bedömer varje resultat mot en checklista, skickar tillbaka det som brister, planerar om och rapporterar." %}

## 1. Den för befälet {#command}

Du pratar med befälhavaren och ingen annan. Den sköter båda ändarna av arbetet.

**Överlämning.** Beskriv vad du vill, så ungefärligt du vill. Befälhavaren avgör vilket projekt det hör till och sätter en agent i arbete i den mappen. Du letar aldrig efter mappen och skriver aldrig någon prompt. Varje agent får samma uppdrag i fem delar:

| Del | Vad den innehåller |
| --- | --- |
| Begäran | Vad du bad om, med dina egna ord |
| Bakgrund | Vad som ledde dit, hämtat ur samtalet |
| Problem | Vad som är fel eller saknas just nu |
| Mål | Vad som måste vara uppfyllt när arbetet är klart |
| Regler | De stående regler som varje agent följer |

**Tillsyn.** Befälhavaren för löpande register över varje agent och kontrollerar varje resultat mot en checklista som skrevs före start. Den bedömer på bevis: filer, kommandoutdata, skärmbilder. Det som brister går tillbaka med luckorna namngivna, och ett avbrutet jobb tas upp igen. Det är det som håller långt arbete på rätt kurs.

Minne, swap och belastning avgör hur många agenter som körs samtidigt, så att datorn förblir din att använda. Att skicka, avboka, avböja och force-pusha stannar vid en spärr som kontrollerar att du har gett ordern.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Ett meddelande blir två uppgifter i två projekt, med en panel som listar varje agent" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Ett meddelande blir två uppgifter i två projekt, med en panel som listar varje agent" loading="lazy">
  <figcaption>Ett meddelande blir två uppgifter i två projekt. Panelen visar varje agent, dess checklista och vad som väntar på dig. Verkligt gränssnitt, demodata.</figcaption>
</figure>

<span id="watch"></span>

## 2. Den tar initiativet {#initiative}

**Den håller sig informerad.** Nya mejl, sms och iMessage läses inom ungefär en minut. Varje timme utanför de tysta timmarna går en hel runda igenom mejl, meddelanden och påminnelser. Anslut fler källor via MCP, skriv in dem i den dagliga kontrollen, så ingår de i samma runda. Du får slutsatsen, tidsfristen i din egen tidszon och nästa steg utan att fråga.

**Den hittar arbete som är värt att göra.** När du är borta och datorn har utrymme använder den det den har lärt sig för att välja något som är värdefullt för dig, arbetar med det och lägger resultatet i din morgonrapport. Arbetet stannar i en avskild mapp: den skickar ingenting och spenderar ingenting.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="En chatt där befälhavaren inleder med en morgonrapport, ett brådskande mejl och en slutförd uppgift" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="En chatt där befälhavaren inleder med en morgonrapport, ett brådskande mejl och en slutförd uppgift" loading="lazy">
  <figcaption>En dag i en enda chatt: morgonrapporten, ett mejl som inte kan vänta och en slutförd uppgift, varje gång på befälhavarens initiativ. Verkligt gränssnitt, demodata.</figcaption>
</figure>

## 3. Den lär sig hur du arbetar {#learn}

Den växer på två sätt: genom minne och självutveckling.

- **Minne** är det den vet: dina önskemål, viktiga fakta, tidigare arbete och dess slutsatser. Varje samtal, enhet och agent delar det.
- **Självutveckling** är hur den arbetar: den förbättrar sina egna arbetsflöden, kontroller och sin kod, och en ändring börjar gälla först när testerna har godkänts.

**Varje rättelse du gör blir en lärdom.** Den känner själv igen rättelsen, skriver ner vad som gick fel, varför, och vad som gäller framöver, och avgör sedan vart lärdomen ska: något att komma ihåg går till minnet, något att göra annorlunda går till självutvecklingen. Du ska inte behöva säga det två gånger.

Du kan läsa, ändra eller stänga av varje post. Agenterna arbetar i de projekt du redan har, med dina egna appar och MCP-servrar. Order kan komma från webben, iPhone-appen, Mac-appen, Discord, Telegram eller rösten, och alla delar ett och samma minne.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Stående order som lärts av rättelser, var och en med datum och omfattning" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Stående order som lärts av rättelser, var och en med datum och omfattning" loading="lazy">
  <figcaption>Stående order som lärts av rättelser, var och en med datum och var den gäller. Verkligt gränssnitt, demodata.</figcaption>
</figure>
