---
lang: fr
project: tenth-legion
title: "Tenth Legion : un commandant et les agents qu'il dirige"
source_hash: f130f4379b53
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Ce que j'ai construit · cliquez sur une carte</p>
  <ol>
    <li><a href="#watch"><strong>Il veille</strong><span>Lit ce qui arrive, parle le premier</span></a></li>
    <li><a href="#command"><strong>Il commande</strong><span>Envoie des agents, juge, replanifie</span></a></li>
    <li><a href="#learn"><strong>Il apprend vos habitudes</strong><span>Chaque correction devient une consigne permanente</span></a></li>
  </ol>
</nav>

## Vue d'ensemble

**You give the order. The legion gets it done.** Tenth Legion, c'est un commandant et les agents qu'il dirige. Le commandant est un service en poste permanent sur un Mac. Il surveille ce qui arrive, planifie le travail, envoie les agents, juge ce qu'ils rapportent et replanifie, jusqu'à ce que l'ordre soit accompli ou qu'il ait besoin de vous. Le commandant et chaque agent sont des sessions Claude Code ; le routage, la vérification, les garde-fous, l'ordonnancement et la mémoire qui les entourent, ainsi que les applications, sont l'apport de ce projet.

{% include svg_figure.liquid name="tenth_legion_team" caption="Un ordre, trois agents à la fois. Chacun travaille dans son propre dossier de projet ; le commandant juge chaque résultat selon une liste de contrôle, renvoie ce qui ne suffit pas, replanifie et rend compte." %}

## 1. Il veille {#watch}

Le commandant n'attend pas qu'on ouvre une fenêtre. Les nouveaux e-mails, SMS et iMessages sont lus en une minute environ. Newsletters, promotions et codes sont écartés ; pour le reste, vous recevez la conclusion, l'échéance dans votre fuseau horaire et la prochaine étape.

Un rapport du matin indique ce qui mérite votre temps, ce qui arrive à échéance et ce que les agents ont fait pendant la nuit. Les réponses sont rédigées à votre demande et ne partent que sur votre ordre.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Une conversation où le commandant ouvre avec un rapport du matin, un e-mail urgent et une tâche terminée" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Une conversation où le commandant ouvre avec un rapport du matin, un e-mail urgent et une tâche terminée" loading="lazy">
  <figcaption>Une journée dans une seule conversation : le rapport du matin, un e-mail qui ne peut pas attendre et une tâche terminée, chaque fois à l'initiative du commandant. Interface réelle, données de démonstration.</figcaption>
</figure>

## 2. Il commande {#command}

Un ordre devient une liste de critères d'acceptation avant le début du travail. Chaque agent opère dans le dossier de projet concerné, selon les instructions de ce dossier, et les tâches sans lien avancent en même temps. Les résultats sont jugés sur preuves : fichiers, sorties de commandes, captures montrant l'état final. Ce qui ne suffit pas est renvoyé avec les manques précisés. Après quatre plans sans progrès, le commandant s'arrête et vous dit ce qu'il a essayé.

La mémoire, le swap et la charge déterminent combien d'agents tournent à la fois, pour que le Mac reste à votre disposition. Envoyer, annuler, refuser ou forcer un push s'arrête à un garde-fou qui vérifie que vous l'avez ordonné.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Un message devient deux tâches dans deux projets, avec un panneau listant chaque agent" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Un message devient deux tâches dans deux projets, avec un panneau listant chaque agent" loading="lazy">
  <figcaption>Un message devient deux tâches dans deux projets. Le panneau montre chaque agent, sa liste de contrôle et ce qui vous attend. Interface réelle, données de démonstration.</figcaption>
</figure>

## 3. Il apprend vos habitudes {#learn}

Une correction se dit une seule fois. Elle est conservée, datée, puis suivie par le commandant et tous les agents, et vous pouvez lire, modifier ou retirer chacune d'elles. Les agents travaillent dans vos projets existants, avec les applications et serveurs MCP que vous utilisez déjà. Les ordres arrivent d'une page web, d'une app iPhone, d'une app Mac, de Discord, de Telegram ou de la voix, dans une seule conversation et avec une seule mémoire.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Consignes permanentes tirées des corrections, chacune avec sa date et sa portée" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Consignes permanentes tirées des corrections, chacune avec sa date et sa portée" loading="lazy">
  <figcaption>Consignes permanentes tirées des corrections, chacune avec sa date et son champ d'application. Interface réelle, données de démonstration.</figcaption>
</figure>
