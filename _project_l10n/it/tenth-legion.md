---
lang: it
project: tenth-legion
title: "Tenth Legion: un comandante e gli agenti che guida"
source_hash: 7c2618dc84a3
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Cosa ho costruito · clicca una scheda</p>
  <ol>
    <li><a href="#command"><strong>Comanda</strong><span>Entra un messaggio, esce il lavoro finito</span></a></li>
    <li><a href="#initiative"><strong>Prende l'iniziativa</strong><span>Sorveglia ogni fonte, lavora mentre riposi</span></a></li>
    <li><a href="#learn"><strong>Impara come lavori</strong><span>Ogni correzione diventa un ordine permanente</span></a></li>
  </ol>
</nav>

## Panoramica

Ogni agente è una sessione di Claude Code. Distribuire il lavoro, controllarlo, fermare le azioni rischiose, la pianificazione, la memoria e le app sono ciò che questo progetto aggiunge.

{% include svg_figure.liquid name="tenth_legion_team" caption="Un ordine, tre agenti insieme. Ognuno lavora nella propria cartella di progetto; il comandante giudica ogni risultato con una lista di controllo, rimanda indietro ciò che non basta, ripianifica e riferisce." %}

## 1. Comanda {#command}

Parli con il comandante e con nessun altro. È lui a gestire entrambi i capi del lavoro.

**Consegna.** Descrivi ciò che vuoi, anche in modo approssimativo. Il comandante capisce a quale progetto appartiene e mette un agente al lavoro in quella cartella. Non devi mai cercare la cartella né scrivere un prompt. Ogni agente riceve lo stesso incarico in cinque parti:

| Parte | Che cosa contiene |
| --- | --- |
| Richiesta | Ciò che hai chiesto, con parole tue |
| Contesto | Che cosa ha portato fin qui, ricavato dalla conversazione |
| Problema | Che cosa non va o manca in questo momento |
| Obiettivo | Che cosa deve essere vero a lavoro finito |
| Regole | Le regole permanenti che ogni agente segue |

**Supervisione.** Il comandante tiene un registro in tempo reale di ogni agente e controlla ogni risultato con una lista scritta prima di iniziare. Giudica sulle prove: file, output dei comandi, schermate. Ciò che non basta torna indietro con le lacune indicate, e un lavoro interrotto viene ripreso. È questo che tiene in rotta un lavoro lungo.

Memoria, swap e carico decidono quanti agenti lavorano insieme, così il Mac resta a tua disposizione. Inviare, annullare, rifiutare e forzare un push si fermano a un controllo che verifica che sia stato un tuo ordine.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Un messaggio diventa due lavori in due progetti, con un pannello che elenca ogni agente" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Un messaggio diventa due lavori in due progetti, con un pannello che elenca ogni agente" loading="lazy">
  <figcaption>Un messaggio diventa due lavori in due progetti. Il pannello mostra ogni agente, la sua lista di controllo e ciò che attende te. Interfaccia reale, dati dimostrativi.</figcaption>
</figure>

<span id="watch"></span>

## 2. Prende l'iniziativa {#initiative}

**Resta informato.** Nuove e-mail, SMS e iMessage vengono letti entro circa un minuto. Ogni ora, fuori dalle ore di silenzio, un giro completo passa per e-mail, messaggi e promemoria. Collega altre fonti tramite MCP, inseriscile nel controllo quotidiano ed entrano nello stesso giro. Ricevi la conclusione, la scadenza nel tuo fuso orario e il passo successivo, senza chiedere.

**Trova un lavoro che vale la pena.** Quando non ci sei e il Mac ha margine, usa ciò che ha imparato per scegliere qualcosa di prezioso per te, ci lavora e mette il risultato nel tuo rapporto mattutino. Questo lavoro resta in una cartella isolata: non invia nulla e non spende nulla.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Una chat in cui il comandante apre con un rapporto mattutino, un'e-mail urgente e un'attività conclusa" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Una chat in cui il comandante apre con un rapporto mattutino, un'e-mail urgente e un'attività conclusa" loading="lazy">
  <figcaption>Una giornata in una sola chat: il rapporto mattutino, un'e-mail che non può aspettare e un'attività conclusa, sempre su iniziativa del comandante. Interfaccia reale, dati dimostrativi.</figcaption>
</figure>

## 3. Impara come lavori {#learn}

Cresce in due modi: memoria ed evoluzione autonoma.

- **La memoria** è ciò che sa: le tue preferenze, i fatti che contano, i lavori passati e le loro conclusioni. Ogni conversazione, dispositivo e agente la condivide.
- **L'evoluzione autonoma** è come lavora: migliora i propri flussi, controlli e codice, e una modifica ha effetto solo dopo che i test sono superati.

**Ogni tua correzione diventa una lezione.** Riconosce la correzione da sé, annota che cosa è andato storto, perché, e che cosa fare d'ora in poi, poi decide dove va la lezione: ciò che va ricordato finisce nella memoria, ciò che va fatto diversamente passa all'evoluzione autonoma. Non dovresti doverlo dire due volte.

Puoi leggere, modificare o disattivare ogni voce. Gli agenti lavorano nei progetti che hai già, con le tue app e i tuoi server MCP. Gli ordini possono arrivare dal web, dall'app per iPhone, dall'app per Mac, da Discord, da Telegram o dalla voce, e tutti condividono una sola memoria.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Ordini permanenti appresi dalle correzioni, ciascuno con data e ambito" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Ordini permanenti appresi dalle correzioni, ciascuno con data e ambito" loading="lazy">
  <figcaption>Ordini permanenti appresi dalle correzioni, ciascuno con la data e dove si applica. Interfaccia reale, dati dimostrativi.</figcaption>
</figure>
