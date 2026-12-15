---
lang: pt
project: tenth-legion
title: "Tenth Legion: um comandante e os agentes que lidera"
source_hash: 651e3df483b1
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>O que construí · clique num cartão</p>
  <ol>
    <li><a href="#command"><strong>Comanda</strong><span>Entra uma mensagem, sai o trabalho feito</span></a></li>
    <li><a href="#initiative"><strong>Toma a iniciativa</strong><span>Vigia cada fonte, trabalha enquanto descansa</span></a></li>
    <li><a href="#learn"><strong>Aprende o seu modo</strong><span>Cada correção torna-se uma ordem permanente</span></a></li>
  </ol>
</nav>

## Visão geral

Cada agente é uma sessão do Claude Code. Distribuir o trabalho, verificá-lo, travar ações arriscadas, o escalonamento, a memória e as apps são o que este projeto acrescenta.

{% include svg_figure.liquid name="tenth_legion_team" caption="Uma ordem, três agentes ao mesmo tempo. Cada um trabalha na sua própria pasta de projeto; o comandante avalia cada resultado com uma lista de verificação, devolve o que fica aquém, replaneia e reporta." %}

## 1. Comanda {#command}

Fala com o comandante e com mais ninguém. Ele cuida das duas pontas do trabalho.

**Entrega.** Descreva o que quer, por mais vago que seja. O comandante determina a que projeto pertence e põe um agente a trabalhar nessa pasta. Nunca procura a pasta nem escreve um prompt. Cada agente recebe as mesmas instruções em cinco partes:

| Parte | O que contém |
| --- | --- |
| Pedido | O que pediu, nas suas próprias palavras |
| Contexto | O que levou a isso, retirado da conversa |
| Problema | O que está mal ou em falta neste momento |
| Objetivo | O que tem de ser verdade quando o trabalho estiver feito |
| Regras | As regras permanentes que cada agente segue |

**Supervisão.** O comandante mantém um registo em direto de cada agente e verifica cada resultado com uma lista escrita antes do início. Avalia por provas: ficheiros, saídas de comandos, capturas de ecrã. O que fica aquém volta com as falhas indicadas, e um trabalho interrompido é retomado. É isto que mantém um trabalho longo no rumo certo.

Memória, swap e carga decidem quantos agentes correm ao mesmo tempo, para que o Mac continue seu. Enviar, cancelar, recusar e forçar um push param num controlo que verifica se foi uma ordem sua.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Uma mensagem torna-se dois trabalhos em dois projetos, com um painel que lista cada agente" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Uma mensagem torna-se dois trabalhos em dois projetos, com um painel que lista cada agente" loading="lazy">
  <figcaption>Uma mensagem torna-se dois trabalhos em dois projetos. O painel mostra cada agente, a sua lista de verificação e o que espera por si. Interface real, dados de demonstração.</figcaption>
</figure>

<span id="watch"></span>

## 2. Toma a iniciativa {#initiative}

**Mantém-se informado.** Novos e-mails, SMS e iMessages são lidos em cerca de um minuto. De hora a hora, uma ronda completa percorre todas as fontes ligadas. Acrescente mais através de MCP e entram na mesma ronda. Recebe a conclusão, o prazo no seu fuso horário e o próximo passo, sem perguntar.

**Encontra trabalho que vale a pena.** Quando não está presente e o Mac tem folga, usa o que aprendeu para escolher algo valioso para si, trabalha nisso e coloca o resultado no seu relatório matinal. Este trabalho fica numa pasta isolada: não envia nada e não gasta nada.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Um chat em que o comandante abre com um relatório matinal, um e-mail urgente e uma tarefa concluída" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Um chat em que o comandante abre com um relatório matinal, um e-mail urgente e uma tarefa concluída" loading="lazy">
  <figcaption>Um dia num só chat: o relatório matinal, um e-mail que não pode esperar e uma tarefa concluída, sempre por iniciativa do comandante. Interface real, dados de demonstração.</figcaption>
</figure>

## 3. Aprende o seu modo {#learn}

Uma correção diz-se uma só vez. Fica guardada com a data e passa a ser seguida pelo comandante e por todos os agentes; pode ler, editar e retirar cada uma. Os agentes trabalham nos projetos que já tem, com as apps e os servidores MCP que já usa. As ordens chegam por uma página web, uma app para iPhone, uma app para Mac, Discord, Telegram ou voz, numa só conversa com uma só memória.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Ordens permanentes aprendidas com as correções, cada uma com data e âmbito" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Ordens permanentes aprendidas com as correções, cada uma com data e âmbito" loading="lazy">
  <figcaption>Ordens permanentes aprendidas com as correções, cada uma com a data e onde se aplica. Interface real, dados de demonstração.</figcaption>
</figure>
