---
layout: page
title: "Tenth Legion: One Commander and the Agents It Leads"
description: "You give the order. The legion gets it done. Tenth Legion is a team of AI agents that lives on your Mac, led by one commander, and the commander is the only one you talk to."
img: assets/img/tenth-legion/cover-v8.jpg
cover: true
film:
  src: assets/video/tenth-legion/tenth-legion-film-en.mp4
  poster: assets/video/tenth-legion/tenth-legion-film-en-poster.jpg
  src_zh: assets/video/tenth-legion/tenth-legion-film-zh.mp4
  poster_zh: assets/video/tenth-legion/tenth-legion-film-zh-poster.jpg
  play_at: [31%, 71%]
  x: https://x.com/Y__HOU/status/2133520978013716573
  bilibili: https://www.bilibili.com/video/BV1x4mfz1EWi
github: https://github.com/YC11Hou/tenth-legion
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
    <li><a href="#command"><strong>It commands</strong><span>One message in, finished work out</span></a></li>
    <li><a href="#initiative"><strong>It takes the initiative</strong><span>Watches every source, works while you rest</span></a></li>
    <li><a href="#learn"><strong>It learns how you work</strong><span>Every correction becomes a standing order</span></a></li>
  </ol>
</nav>

## Overview

Every agent is a Claude Code session. Handing out the work, checking it, stopping risky actions, scheduling, memory and the apps are what this project adds.

{% include svg_figure.liquid name="tenth_legion_team" caption="One order, three agents at once. Each works in its own project folder; the commander judges each result against a checklist, sends back what falls short, plans again and reports." %}

## 1. It commands {#command}

You talk to the commander and to no one else. It runs both ends of the work.

**Hand-off.** Describe what you want, as roughly as you like. The commander works out which project it belongs to and puts an agent to work in that folder. You never look for the folder or write a prompt. Every agent receives the same five-part brief:

| Part | What it carries |
| --- | --- |
| Request | What you asked for, in your own words |
| Background | What led to it, taken from the conversation |
| Problem | What is wrong or missing right now |
| Goal | What has to be true when the work is done |
| Rules | The standing rules every agent works under |

**Oversight.** The commander keeps a live record of every agent and checks each result against a checklist written before the start. It judges on evidence: files, command output, screenshots. What falls short goes back with the gaps named, and a job that was cut off is picked up again. That is what keeps long work on course.

Memory, swap and load decide how many agents run at once, so the Mac stays yours to use. Sending, cancelling, declining and force-pushing stop at a gate that checks you gave the order.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="One message becomes two jobs in two projects, with a panel listing every agent" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="One message becomes two jobs in two projects, with a panel listing every agent" loading="lazy">
  <figcaption>One message becomes two jobs in two projects. The panel shows every agent, its checklist and what waits for you. Real interface, demo data.</figcaption>
</figure>

<span id="watch"></span>

## 2. It takes the initiative {#initiative}

**It stays informed.** New mail, SMS and iMessages are read within about a minute. Every hour outside quiet hours, a full round goes through mail, messages and reminders. Connect more through MCP, list them in the daily check, and they join the same round. You get the conclusion, the deadline in your own time zone, and the next step, without asking.

**It finds work worth doing.** When you are away and the Mac has room to spare, it uses what it has learned to choose something valuable to you, works on it, and puts the result in your morning report. This work stays in one sealed folder: it sends nothing and spends nothing.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="A chat in which the commander opens with a morning report, an urgent mail and a finished task" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="A chat in which the commander opens with a morning report, an urgent mail and a finished task" loading="lazy">
  <figcaption>A day in one chat: the morning report, a mail that cannot wait, and a finished task, each opened by the commander. Real interface, demo data.</figcaption>
</figure>

## 3. It learns how you work {#learn}

It grows in two ways: memory and self-evolution.

- **Memory** is what it knows: your preferences, the facts that matter, past work and its conclusions. Every conversation, device and agent shares it.
- **Self-evolution** is how it works: it improves its own workflows, checks and code, and a change takes effect only after the tests pass.

**Every correction you make becomes a lesson.** It recognizes the correction by itself, writes down what went wrong, why, and what to do from now on, then decides where the lesson goes: something to remember goes into memory, something to do differently goes to self-evolution. You should not have to say it twice.

You can read, edit or switch off every entry. Agents work inside the projects you already have, with your own apps and MCP servers. Orders can come from the web, the iPhone app, the Mac app, Discord, Telegram or voice, and all of them share one memory.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Standing orders learned from corrections, each with its date and scope" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Standing orders learned from corrections, each with its date and scope" loading="lazy">
  <figcaption>Standing orders learned from corrections, each with its date and where it applies. Real interface, demo data.</figcaption>
</figure>
