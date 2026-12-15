---
lang: fr
project: tenth-legion
title: "Tenth Legion : un commandant et les agents qu'il dirige"
source_hash: 7c2618dc84a3
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Ce que j'ai construit · cliquez sur une carte</p>
  <ol>
    <li><a href="#command"><strong>Il commande</strong><span>Un message à l'entrée, un travail fini à la sortie</span></a></li>
    <li><a href="#initiative"><strong>Il prend l'initiative</strong><span>Surveille chaque source, travaille pendant votre repos</span></a></li>
    <li><a href="#learn"><strong>Il apprend votre façon de travailler</strong><span>Chaque correction devient une consigne permanente</span></a></li>
  </ol>
</nav>

## Vue d'ensemble

Chaque agent est une session Claude Code. La répartition du travail, la vérification, le blocage des actions risquées, l'ordonnancement, la mémoire et les applications sont l'apport de ce projet.

{% include svg_figure.liquid name="tenth_legion_team" caption="Un ordre, trois agents à la fois. Chacun travaille dans son propre dossier de projet ; le commandant juge chaque résultat selon une liste de contrôle, renvoie ce qui ne suffit pas, replanifie et rend compte." %}

## 1. Il commande {#command}

Vous parlez au commandant, et à personne d'autre. Il tient les deux bouts du travail.

**Transmission.** Décrivez ce que vous voulez, aussi approximativement que vous le souhaitez. Le commandant détermine à quel projet cela appartient et met un agent au travail dans ce dossier. Vous n'avez jamais à chercher le dossier ni à écrire de prompt. Chaque agent reçoit les mêmes consignes en cinq parties :

| Partie | Ce qu'elle contient |
| --- | --- |
| Demande | Ce que vous avez demandé, dans vos propres mots |
| Contexte | Ce qui y a mené, tiré de la conversation |
| Problème | Ce qui ne va pas ou manque en ce moment |
| Objectif | Ce qui doit être vrai une fois le travail terminé |
| Règles | Les règles permanentes que suit chaque agent |

**Supervision.** Le commandant tient un suivi en direct de chaque agent et vérifie chaque résultat selon une liste établie avant le début. Il juge sur preuves : fichiers, sorties de commandes, captures d'écran. Ce qui ne suffit pas est renvoyé avec les manques précisés, et une tâche interrompue est reprise. C'est ce qui maintient un long travail sur la bonne voie.

La mémoire, le swap et la charge déterminent combien d'agents tournent à la fois, pour que le Mac reste à votre disposition. Envoyer, annuler, refuser ou forcer un push s'arrête à un garde-fou qui vérifie que vous l'avez ordonné.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Un message devient deux tâches dans deux projets, avec un panneau listant chaque agent" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Un message devient deux tâches dans deux projets, avec un panneau listant chaque agent" loading="lazy">
  <figcaption>Un message devient deux tâches dans deux projets. Le panneau montre chaque agent, sa liste de contrôle et ce qui vous attend. Interface réelle, données de démonstration.</figcaption>
</figure>

<span id="watch"></span>

## 2. Il prend l'initiative {#initiative}

**Il reste informé.** Les nouveaux e-mails, SMS et iMessages sont lus en une minute environ. Chaque heure, hors plages de silence, un tour complet passe par les e-mails, les messages et les rappels. Connectez d'autres sources par MCP, inscrivez-les dans la vérification quotidienne, et elles rejoignent le même tour. Vous recevez la conclusion, l'échéance dans votre fuseau horaire et la prochaine étape, sans rien demander.

**Il trouve un travail utile.** Quand vous êtes absent et que le Mac a de la marge, il se sert de ce qu'il a appris pour choisir quelque chose de précieux pour vous, y travaille et place le résultat dans votre rapport du matin. Ce travail reste dans un dossier isolé : il n'envoie rien et ne dépense rien.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Une conversation où le commandant ouvre avec un rapport du matin, un e-mail urgent et une tâche terminée" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Une conversation où le commandant ouvre avec un rapport du matin, un e-mail urgent et une tâche terminée" loading="lazy">
  <figcaption>Une journée dans une seule conversation : le rapport du matin, un e-mail qui ne peut pas attendre et une tâche terminée, chaque fois à l'initiative du commandant. Interface réelle, données de démonstration.</figcaption>
</figure>

## 3. Il apprend votre façon de travailler {#learn}

Il progresse de deux façons : la mémoire et l'auto-évolution.

- **La mémoire**, c'est ce qu'il sait : vos préférences, les faits importants, les travaux passés et leurs conclusions. Chaque conversation, appareil et agent la partage.
- **L'auto-évolution**, c'est sa façon de travailler : il améliore ses propres procédures, contrôles et code, et un changement ne prend effet qu'une fois les tests réussis.

**Chacune de vos corrections devient une leçon.** Il reconnaît la correction de lui-même, note ce qui n'allait pas, pourquoi, et ce qu'il faut faire désormais, puis décide où va la leçon : ce qu'il faut retenir va dans la mémoire, ce qu'il faut faire autrement va à l'auto-évolution. Vous ne devriez pas avoir à le dire deux fois.

Vous pouvez lire, modifier ou désactiver chaque entrée. Les agents travaillent dans vos projets existants, avec vos propres applications et serveurs MCP. Les ordres peuvent venir du web, de l'app iPhone, de l'app Mac, de Discord, de Telegram ou de la voix, et tous partagent une seule mémoire.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Consignes permanentes tirées des corrections, chacune avec sa date et sa portée" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Consignes permanentes tirées des corrections, chacune avec sa date et sa portée" loading="lazy">
  <figcaption>Consignes permanentes tirées des corrections, chacune avec sa date et son champ d'application. Interface réelle, données de démonstration.</figcaption>
</figure>
