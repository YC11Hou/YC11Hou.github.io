---
lang: de
project: tenth-legion
title: "Tenth Legion: ein Kommandant und die Agenten, die er führt"
source_hash: f130f4379b53
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Was ich gebaut habe · Karte anklicken zum Springen</p>
  <ol>
    <li><a href="#watch"><strong>Er hält Wache</strong><span>Liest, was eingeht, und meldet sich zuerst</span></a></li>
    <li><a href="#command"><strong>Er führt</strong><span>Schickt Agenten los, urteilt, plant neu</span></a></li>
    <li><a href="#learn"><strong>Er lernt deine Art</strong><span>Jede Korrektur wird zum Dauerbefehl</span></a></li>
  </ol>
</nav>

## Überblick

**You give the order. The legion gets it done.** Tenth Legion besteht aus einem Kommandanten und den Agenten, die er führt. Der Kommandant ist ein Dienst, der dauerhaft auf einem Mac läuft. Er beobachtet, was eingeht, plant die Arbeit, schickt die Agenten los, beurteilt ihre Ergebnisse und plant neu, bis der Befehl erledigt ist oder er dich braucht. Der Kommandant und jeder Agent sind Claude-Code-Sitzungen; Routing, Prüfung, Freigaben, Ablaufplanung und Gedächtnis um sie herum sowie die Apps sind der Beitrag dieses Projekts.

{% include svg_figure.liquid name="tenth_legion_team" caption="Ein Befehl, drei Agenten gleichzeitig. Jeder arbeitet in seinem eigenen Projektordner; der Kommandant prüft jedes Ergebnis anhand einer Checkliste, schickt Unzureichendes zurück, plant neu und berichtet." %}

## 1. Er hält Wache {#watch}

Der Kommandant wartet nicht, bis jemand ein Fenster öffnet. Neue E-Mails, SMS und iMessages werden innerhalb von etwa einer Minute gelesen. Newsletter, Werbung und Codes fallen weg; vom Rest erhältst du das Fazit, die Frist in deiner Zeitzone und den nächsten Schritt.

Ein Morgenbericht nennt, was deine Zeit wert ist, was fällig ist und was die Agenten über Nacht getan haben. Antworten entstehen auf deinen Wunsch und gehen nur auf deinen Befehl hinaus.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Ein Chat, in dem der Kommandant mit Morgenbericht, dringender E-Mail und erledigter Aufgabe beginnt" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Ein Chat, in dem der Kommandant mit Morgenbericht, dringender E-Mail und erledigter Aufgabe beginnt" loading="lazy">
  <figcaption>Ein Tag in einem Chat: der Morgenbericht, eine E-Mail, die nicht warten kann, und eine erledigte Aufgabe, jeweils vom Kommandanten eröffnet. Echte Oberfläche, Demodaten.</figcaption>
</figure>

## 2. Er führt {#command}

Vor Arbeitsbeginn wird aus dem Befehl eine Abnahme-Checkliste. Jeder Agent arbeitet in seinem Projektordner nach dessen eigenen Anweisungen, und voneinander unabhängige Aufgaben laufen gleichzeitig. Beurteilt wird nach Belegen: Dateien, Befehlsausgaben, Screenshots des fertigen Zustands. Was nicht genügt, geht mit benannten Lücken zurück. Nach vier Plänen ohne Fortschritt hält der Kommandant an und sagt dir, was er versucht hat.

Arbeitsspeicher, Swap und Last bestimmen, wie viele Agenten gleichzeitig laufen, damit der Mac für dich nutzbar bleibt. Senden, Absagen, Ablehnen und Force-Push halten an einer Schranke, die prüft, ob du es befohlen hast.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Eine Nachricht wird zu zwei Aufgaben in zwei Projekten, daneben eine Liste aller Agenten" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Eine Nachricht wird zu zwei Aufgaben in zwei Projekten, daneben eine Liste aller Agenten" loading="lazy">
  <figcaption>Eine Nachricht wird zu zwei Aufgaben in zwei Projekten. Die Seitenleiste zeigt jeden Agenten, seine Checkliste und was auf dich wartet. Echte Oberfläche, Demodaten.</figcaption>
</figure>

## 3. Er lernt deine Art {#learn}

Eine Korrektur sagst du nur einmal. Sie wird mit Datum gespeichert und von da an vom Kommandanten und allen Agenten befolgt; jede lässt sich lesen, ändern und außer Kraft setzen. Die Agenten arbeiten in deinen vorhandenen Projekten, mit den Apps und MCP-Servern, die du schon nutzt. Befehle kommen über Webseite, iPhone-App, Mac-App, Discord, Telegram oder Sprache, in einem Gespräch mit einem Gedächtnis.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Aus Korrekturen gelernte Dauerbefehle, jeweils mit Datum und Geltungsbereich" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Aus Korrekturen gelernte Dauerbefehle, jeweils mit Datum und Geltungsbereich" loading="lazy">
  <figcaption>Aus Korrekturen gelernte Dauerbefehle, jeweils mit Datum und Geltungsbereich. Echte Oberfläche, Demodaten.</figcaption>
</figure>
