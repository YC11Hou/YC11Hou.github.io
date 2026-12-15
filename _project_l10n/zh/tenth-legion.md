---
lang: zh
project: tenth-legion
title: "Tenth Legion：一位指挥官和它率领的 agent"
source_hash: 7c2618dc84a3
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>我做的部分 · 点击卡片跳转</p>
  <ol>
    <li><a href="#command"><strong>指挥</strong><span>一句话进来，成果交出去</span></a></li>
    <li><a href="#initiative"><strong>主动</strong><span>盯着每个来源，你休息时它在工作</span></a></li>
    <li><a href="#learn"><strong>越用越懂你</strong><span>每次纠正都成为长期命令</span></a></li>
  </ol>
</nav>

## 概述

每个 agent 都是一个 Claude Code 会话；派活、检查、拦截、调度、记忆和各端 App 是这个项目自己做的部分。

{% include svg_figure.liquid name="tenth_legion_team" caption="一条命令，三个 agent 同时出动。每个 agent 在自己的项目文件夹里工作；指挥官对照清单评判每份结果，不达标的打回，再规划，最后汇报。" %}

## 1. 指挥 {#command}

你只和指挥官沟通，工作的两头都由它负责。

**转达。** 你说个大概就行。指挥官会判断这件事属于哪个项目，让 agent 到对应的文件夹里去做。你不用找文件夹，也不用写提示词。每个 agent 拿到的都是同一套五项任务书：

| 项 | 内容 |
| --- | --- |
| 要求 | 你的原话 |
| 背景 | 这件事的来龙去脉，从对话里整理 |
| 问题 | 现在哪里不对，或者还缺什么 |
| 目标 | 做到什么样才算完成 |
| 规则 | 每个 agent 都要遵守的固定规矩 |

**验收。** 指挥官实时记录每个 agent 的进展，按开工前定好的清单逐条检查，只认证据：文件、命令输出、截图。不合格就指出差在哪、打回重做；中断了就接着做。耗时长的工作，靠这一套才稳得住。

同时开几个 agent，由内存和负载决定，不影响你用电脑。发送、取消、拒绝、强制推送这类动作，会先核对是不是你下的命令。

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="一条消息变成两个项目里的两件活，旁边的面板列出每个 agent" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="一条消息变成两个项目里的两件活，旁边的面板列出每个 agent" loading="lazy">
  <figcaption>一条消息变成两个项目里的两件活。面板显示每个 agent、它的清单，以及等你处理的事。真实界面，演示数据。</figcaption>
</figure>

<span id="watch"></span>

## 2. 主动 {#initiative}

**掌握情况。** 新邮件、短信和 iMessage 大约一分钟内读到；静默时段以外，每小时再把邮件、消息和提醒完整查一遍。通过 MCP 可以接入更多来源，写进检查清单后就一起查。你直接看到结论、按你所在时区换算好的截止时间和下一步，不用开口问。

**自己找事做。** 你不在、电脑也有余力时，它会根据掌握的信息，挑一件对你有价值的事去做，把结果放进晨报。这些工作只在一个隔离的文件夹里进行，不对外发送，也不花钱。

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="一段对话，指挥官依次主动发来晨报、紧急邮件和完成的任务" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="一段对话，指挥官依次主动发来晨报、紧急邮件和完成的任务" loading="lazy">
  <figcaption>同一段对话里的一天：晨报、一封不能等的邮件、一项完成的任务，都由指挥官主动开口。真实界面，演示数据。</figcaption>
</figure>

## 3. 越用越懂你 {#learn}

它靠两样东西成长：记忆和自进化。

- **记忆**：它知道的事。你的偏好、重要的事实、做过的事和结论，所有对话、所有设备、每个 agent 共用一份。
- **自进化**：它做事的方法。流程、检查和代码由它自己改进，测试通过再生效。

**你的每次纠正，都会成为一条教训。** 它自己识别出来，记下错在哪、为什么错、以后怎么做，再自己判断存到哪边：该记住的存进记忆，该改做法的交给自进化。同一个错，你不用说第二遍。

每一条你都能查看、修改和停用。agent 直接在你已有的项目里工作，用你已有的应用和 MCP 服务器。命令可以来自网页、iPhone App、Mac App、Discord、Telegram 或语音，共用一份记忆。

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="从纠正中学到的长期命令，每条都有日期和适用范围" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="从纠正中学到的长期命令，每条都有日期和适用范围" loading="lazy">
  <figcaption>从纠正中学到的长期命令，每条都标明日期和适用范围。真实界面，演示数据。</figcaption>
</figure>
