---
lang: de
project: tenth-legion
title: "Tenth Legion: ein Kommandant und die Agenten, die er führt"
source_hash: 7c2618dc84a3
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Was ich gebaut habe · Karte anklicken zum Springen</p>
  <ol>
    <li><a href="#command"><strong>Er führt</strong><span>Eine Nachricht rein, fertige Arbeit raus</span></a></li>
    <li><a href="#initiative"><strong>Er ergreift die Initiative</strong><span>Behält jede Quelle im Blick, arbeitet, während du ruhst</span></a></li>
    <li><a href="#learn"><strong>Er lernt, wie du arbeitest</strong><span>Jede Korrektur wird zum Dauerbefehl</span></a></li>
  </ol>
</nav>

## Überblick

Jeder Agent ist eine Claude-Code-Sitzung. Arbeitsverteilung, Prüfung, das Anhalten riskanter Aktionen, Ablaufplanung, Gedächtnis und die Apps sind der Beitrag dieses Projekts.

{% include svg_figure.liquid name="tenth_legion_team" caption="Ein Befehl, drei Agenten gleichzeitig. Jeder arbeitet in seinem eigenen Projektordner; der Kommandant prüft jedes Ergebnis anhand einer Checkliste, schickt Unzureichendes zurück, plant neu und berichtet." %}

## 1. Er führt {#command}

Du sprichst mit dem Kommandanten und mit niemandem sonst. Er verantwortet beide Enden der Arbeit.

**Übergabe.** Beschreib, was du willst, so grob du magst. Der Kommandant findet heraus, zu welchem Projekt es gehört, und setzt in diesem Ordner einen Agenten an die Arbeit. Du suchst nie den Ordner und schreibst nie einen Prompt. Jeder Agent erhält denselben fünfteiligen Auftrag:

| Teil | Was er enthält |
| --- | --- |
| Anfrage | Worum du gebeten hast, in deinen eigenen Worten |
| Hintergrund | Was dazu geführt hat, aus dem Gespräch entnommen |
| Problem | Was gerade nicht stimmt oder fehlt |
| Ziel | Was am Ende der Arbeit erfüllt sein muss |
| Regeln | Die dauerhaften Regeln, nach denen jeder Agent arbeitet |

**Aufsicht.** Der Kommandant führt laufend Buch über jeden Agenten und prüft jedes Ergebnis anhand einer vor Beginn geschriebenen Checkliste. Er urteilt nach Belegen: Dateien, Befehlsausgaben, Screenshots. Was nicht genügt, geht mit benannten Lücken zurück, und eine abgebrochene Aufgabe wird wieder aufgenommen. Das hält lange Arbeit auf Kurs.

Arbeitsspeicher, Swap und Last bestimmen, wie viele Agenten gleichzeitig laufen, damit der Mac für dich nutzbar bleibt. Senden, Absagen, Ablehnen und Force-Push halten an einer Schranke, die prüft, ob du es befohlen hast.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Eine Nachricht wird zu zwei Aufgaben in zwei Projekten, daneben eine Liste aller Agenten" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Eine Nachricht wird zu zwei Aufgaben in zwei Projekten, daneben eine Liste aller Agenten" loading="lazy">
  <figcaption>Eine Nachricht wird zu zwei Aufgaben in zwei Projekten. Die Seitenleiste zeigt jeden Agenten, seine Checkliste und was auf dich wartet. Echte Oberfläche, Demodaten.</figcaption>
</figure>

<span id="watch"></span>

## 2. Er ergreift die Initiative {#initiative}

**Er bleibt informiert.** Neue E-Mails, SMS und iMessages werden innerhalb von etwa einer Minute gelesen. Außerhalb der Ruhezeiten geht jede Stunde ein vollständiger Durchgang durch E-Mails, Nachrichten und Erinnerungen. Binde über MCP weitere Quellen an, trage sie in die tägliche Prüfung ein, und sie gehören zum selben Durchgang. Du erhältst ungefragt das Fazit, die Frist in deiner Zeitzone und den nächsten Schritt.

**Er findet lohnende Arbeit.** Wenn du nicht da bist und der Mac Reserven hat, nutzt er, was er gelernt hat, um etwas Wertvolles für dich auszuwählen, arbeitet daran und legt das Ergebnis in deinen Morgenbericht. Diese Arbeit bleibt in einem abgeschotteten Ordner: Er verschickt nichts und gibt nichts aus.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Ein Chat, in dem der Kommandant mit Morgenbericht, dringender E-Mail und erledigter Aufgabe beginnt" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Ein Chat, in dem der Kommandant mit Morgenbericht, dringender E-Mail und erledigter Aufgabe beginnt" loading="lazy">
  <figcaption>Ein Tag in einem Chat: der Morgenbericht, eine E-Mail, die nicht warten kann, und eine erledigte Aufgabe, jeweils vom Kommandanten eröffnet. Echte Oberfläche, Demodaten.</figcaption>
</figure>

## 3. Er lernt, wie du arbeitest {#learn}

Er wächst auf zwei Wegen: durch Gedächtnis und Selbstentwicklung.

- **Gedächtnis** ist, was er weiß: deine Vorlieben, wichtige Fakten, frühere Arbeit und ihre Ergebnisse. Jedes Gespräch, jedes Gerät und jeder Agent teilt es.
- **Selbstentwicklung** ist, wie er arbeitet: Er verbessert seine eigenen Abläufe, Prüfungen und seinen Code, und eine Änderung gilt erst, wenn die Tests bestanden sind.

**Jede deiner Korrekturen wird zu einer Lektion.** Er erkennt die Korrektur von selbst, hält fest, was falsch war, warum, und was künftig zu tun ist, und entscheidet dann, wohin die Lektion gehört: Was er sich merken soll, kommt ins Gedächtnis; was er anders machen soll, geht an die Selbstentwicklung. Du solltest es nicht zweimal sagen müssen.

Du kannst jeden Eintrag lesen, ändern oder abschalten. Die Agenten arbeiten in den Projekten, die du schon hast, mit deinen eigenen Apps und MCP-Servern. Befehle können aus dem Web, der iPhone-App, der Mac-App, Discord, Telegram oder per Sprache kommen, und alle teilen ein Gedächtnis.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Aus Korrekturen gelernte Dauerbefehle, jeweils mit Datum und Geltungsbereich" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Aus Korrekturen gelernte Dauerbefehle, jeweils mit Datum und Geltungsbereich" loading="lazy">
  <figcaption>Aus Korrekturen gelernte Dauerbefehle, jeweils mit Datum und Geltungsbereich. Echte Oberfläche, Demodaten.</figcaption>
</figure>
