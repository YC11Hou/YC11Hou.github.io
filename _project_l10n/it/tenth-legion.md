---
lang: it
project: tenth-legion
title: "Tenth Legion: un comandante e gli agenti che guida"
source_hash: f130f4379b53
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Cosa ho costruito · clicca una scheda</p>
  <ol>
    <li><a href="#watch"><strong>Fa la guardia</strong><span>Legge ciò che arriva e parla per primo</span></a></li>
    <li><a href="#command"><strong>Comanda</strong><span>Invia agenti, giudica, ripianifica</span></a></li>
    <li><a href="#learn"><strong>Impara le tue abitudini</strong><span>Ogni correzione diventa un ordine permanente</span></a></li>
  </ol>
</nav>

## Panoramica

**You give the order. The legion gets it done.** Tenth Legion è un comandante con gli agenti che guida. Il comandante è un servizio sempre in servizio su un Mac. Osserva ciò che arriva, pianifica il lavoro, invia gli agenti, giudica ciò che riportano e ripianifica, finché l'ordine è compiuto o ha bisogno di te. Il comandante e ogni agente sono sessioni di Claude Code; instradamento, verifica, controlli, pianificazione e memoria attorno a essi, insieme alle app, sono ciò che questo progetto aggiunge.

{% include svg_figure.liquid name="tenth_legion_team" caption="Un ordine, tre agenti insieme. Ognuno lavora nella propria cartella di progetto; il comandante giudica ogni risultato con una lista di controllo, rimanda indietro ciò che non basta, ripianifica e riferisce." %}

## 1. Fa la guardia {#watch}

Il comandante non aspetta che si apra una finestra. Nuove e-mail, SMS e iMessage vengono letti entro circa un minuto. Newsletter, promozioni e codici vengono scartati; del resto ricevi la conclusione, la scadenza nel tuo fuso orario e il passo successivo.

Un rapporto mattutino indica cosa merita il tuo tempo, cosa è in scadenza e cosa hanno fatto gli agenti durante la notte. Le risposte si scrivono quando le chiedi e partono solo su tuo ordine.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Una chat in cui il comandante apre con un rapporto mattutino, un'e-mail urgente e un'attività conclusa" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Una chat in cui il comandante apre con un rapporto mattutino, un'e-mail urgente e un'attività conclusa" loading="lazy">
  <figcaption>Una giornata in una sola chat: il rapporto mattutino, un'e-mail che non può aspettare e un'attività conclusa, sempre su iniziativa del comandante. Interfaccia reale, dati dimostrativi.</figcaption>
</figure>

## 2. Comanda {#command}

Prima di iniziare, l'ordine diventa una lista di criteri di accettazione. Ogni agente lavora nella cartella del progetto a cui appartiene, secondo le istruzioni di quella cartella, e i lavori indipendenti procedono insieme. I risultati si giudicano sulle prove: file, output dei comandi, schermate che mostrano lo stato finale. Ciò che non basta torna indietro con le lacune indicate. Dopo quattro piani senza progressi il comandante si ferma e ti dice cosa ha tentato.

Memoria, swap e carico decidono quanti agenti lavorano insieme, così il Mac resta a tua disposizione. Inviare, annullare, rifiutare e forzare un push si fermano a un controllo che verifica che sia stato un tuo ordine.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Un messaggio diventa due lavori in due progetti, con un pannello che elenca ogni agente" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Un messaggio diventa due lavori in due progetti, con un pannello che elenca ogni agente" loading="lazy">
  <figcaption>Un messaggio diventa due lavori in due progetti. Il pannello mostra ogni agente, la sua lista di controllo e ciò che attende te. Interfaccia reale, dati dimostrativi.</figcaption>
</figure>

## 3. Impara le tue abitudini {#learn}

Una correzione si dice una volta sola. Viene conservata con la data e da allora seguita dal comandante e da ogni agente; puoi leggere, modificare e ritirare ciascuna. Gli agenti lavorano nei progetti che hai già, con le app e i server MCP che già usi. Gli ordini arrivano da una pagina web, un'app per iPhone, un'app per Mac, Discord, Telegram o la voce, in un'unica conversazione con un'unica memoria.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Ordini permanenti appresi dalle correzioni, ciascuno con data e ambito" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Ordini permanenti appresi dalle correzioni, ciascuno con data e ambito" loading="lazy">
  <figcaption>Ordini permanenti appresi dalle correzioni, ciascuno con la data e dove si applica. Interfaccia reale, dati dimostrativi.</figcaption>
</figure>
