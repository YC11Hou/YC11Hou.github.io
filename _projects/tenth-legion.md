---
layout: page
title: "Tenth Legion: One Commander and the Agents It Leads"
description: You give the order. The legion gets it done. One commander on your Mac watches what comes in, plans the work, sends agents out, judges what they bring back and plans again, until the order is done or it needs you.
img: assets/img/tenth-legion/poster.jpg
importance: 5
category: side
org: side
i18n_key: tenth_legion
start: 2026-09
end: 2026-12
meta: Claude Code · Python · macOS
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>What I built · click a card to jump</p>
  <ol>
    <li><a href="#watch"><strong>It keeps watch</strong><span>Reads what comes in, speaks first</span></a></li>
    <li><a href="#command"><strong>It commands</strong><span>Sends agents out, judges, plans again</span></a></li>
    <li><a href="#learn"><strong>It learns your ways</strong><span>Every correction becomes a standing order</span></a></li>
  </ol>
</nav>

## Overview

**You give the order. The legion gets it done.** Tenth Legion is one commander and the agents it leads. The commander is a service that stays on duty on a Mac. It watches what comes in, plans the work, sends the agents out, judges what they bring back, and plans again, until the order is done or it needs you. The commander and every agent are Claude Code sessions; the routing, checking, gates, scheduling and memory around them, and the apps, are what this project adds.

{% include svg_figure.liquid name="tenth_legion_team" caption="One order, three agents at once. Each works in its own project folder; the commander judges each result against a checklist, sends back what falls short, plans again and reports." %}

## 1. It keeps watch {#watch}

The commander does not wait for a window to be opened. New mail, SMS and iMessages are read within about a minute. Newsletters, promotions and codes are dropped; for the rest you get the conclusion, the deadline in your own time zone, and the next step.

A morning report says what is worth your time, what is due, and what the agents did overnight. Replies are written when you ask and go out only on your order.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="A chat in which the commander opens with a morning report, an urgent mail and a finished task" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="A chat in which the commander opens with a morning report, an urgent mail and a finished task" loading="lazy">
  <figcaption>A day in one chat: the morning report, a mail that cannot wait, and a finished task, each opened by the commander. Real interface, demo data.</figcaption>
</figure>

## 2. It commands {#command}

An order becomes an acceptance checklist before the work starts. Each agent runs in the project folder it belongs to, under that folder's own instructions, and unrelated jobs run at the same time. Results are judged on evidence: files, command output, screenshots that show the finished state. What falls short goes back with the gaps named. After four plans without progress the commander stops and tells you what it tried.

Memory, swap and load decide how many agents run at once, so the Mac stays yours to use. Sending, cancelling, declining and force-pushing stop at a gate that checks you gave the order.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="One message becomes two jobs in two projects, with a panel listing every agent" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="One message becomes two jobs in two projects, with a panel listing every agent" loading="lazy">
  <figcaption>One message becomes two jobs in two projects. The panel shows every agent, its checklist and what waits for you. Real interface, demo data.</figcaption>
</figure>

## 3. It learns your ways {#learn}

Say a correction once. It is kept, dated, and followed by the commander and every agent from then on, and you can read, edit and retire each one. The agents work in the projects you already have, with the apps and MCP servers you already use. Orders come from a web page, an iPhone app, a Mac app, Discord, Telegram or voice, in one conversation with one memory.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Standing orders learned from corrections, each with its date and scope" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Standing orders learned from corrections, each with its date and scope" loading="lazy">
  <figcaption>Standing orders learned from corrections, each with its date and where it applies. Real interface, demo data.</figcaption>
</figure>
