---
lang: zh
project: tenth-legion
title: "Tenth Legion：一位指挥官和它率领的 agent"
source_hash: f130f4379b53
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>我做的部分 · 点击卡片跳转</p>
  <ol>
    <li><a href="#watch"><strong>守望</strong><span>读进来的消息，主动开口</span></a></li>
    <li><a href="#command"><strong>指挥</strong><span>派出 agent，评判，再规划</span></a></li>
    <li><a href="#learn"><strong>越用越懂你</strong><span>每次纠正都成为长期命令</span></a></li>
  </ol>
</nav>

## 概述

**You give the order. The legion gets it done.** Tenth Legion 是一位指挥官和它率领的 agent。指挥官是常驻在 Mac 上的服务：留意进来的消息，规划工作，派出 agent，评判带回的结果，再重新规划，直到命令完成，或需要你出面。指挥官和每个 agent 都是 Claude Code 会话；围绕它们的路由、核验、闸门、调度和记忆，以及各端 App，是这个项目所做的部分。

{% include svg_figure.liquid name="tenth_legion_team" caption="一条命令，三个 agent 同时出动。每个 agent 在自己的项目文件夹里工作；指挥官对照清单评判每份结果，不达标的打回，再规划，最后汇报。" %}

## 1. 守望 {#watch}

指挥官不等你打开窗口。新邮件、短信和 iMessage 约一分钟内读完。订阅、推广和验证码直接略过；其余的告诉你结论、按你所在时区换算的截止时间，以及下一步。

每天早上的报告写明什么值得你花时间、什么快到期、agent 夜里做了什么。回信在你要求时才写，得到你的命令才发出。

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="一段对话，指挥官依次主动发来晨报、紧急邮件和完成的任务" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="一段对话，指挥官依次主动发来晨报、紧急邮件和完成的任务" loading="lazy">
  <figcaption>同一段对话里的一天：晨报、一封不能等的邮件、一项完成的任务，都由指挥官主动开口。真实界面，演示数据。</figcaption>
</figure>

## 2. 指挥 {#command}

开工之前，命令先变成一份验收清单。每个 agent 在所属的项目文件夹里、按该文件夹自己的规则工作，互不相关的活同时进行。评判只看证据：文件、命令输出、能看到完成状态的截图。不达标的写明缺口后打回。连续四次规划都没有进展，指挥官就停下来，告诉你试过什么。

同时跑几个 agent 由内存、swap 和负载决定，Mac 始终留给你用。发送、取消、拒绝和强制推送会停在闸门前，确认是你下的命令才放行。

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="一条消息变成两个项目里的两件活，旁边的面板列出每个 agent" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="一条消息变成两个项目里的两件活，旁边的面板列出每个 agent" loading="lazy">
  <figcaption>一条消息变成两个项目里的两件活。面板显示每个 agent、它的清单，以及等你处理的事。真实界面，演示数据。</figcaption>
</figure>

## 3. 越用越懂你 {#learn}

纠正只需说一次。它会连同日期保存下来，从此指挥官和每个 agent 都照办；每一条你都可以查看、修改和停用。agent 就在你已有的项目里工作，用你已有的应用和 MCP 服务器。命令可以来自网页、iPhone App、Mac App、Discord、Telegram 或语音，共用一段对话、一份记忆。

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="从纠正中学到的长期命令，每条都有日期和适用范围" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="从纠正中学到的长期命令，每条都有日期和适用范围" loading="lazy">
  <figcaption>从纠正中学到的长期命令，每条都标明日期和适用范围。真实界面，演示数据。</figcaption>
</figure>
