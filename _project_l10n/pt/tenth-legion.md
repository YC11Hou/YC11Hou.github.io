---
lang: pt
project: tenth-legion
title: "Tenth Legion: um comandante e os agentes que lidera"
source_hash: f130f4379b53
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>O que construí · clique num cartão</p>
  <ol>
    <li><a href="#watch"><strong>Mantém a vigia</strong><span>Lê o que chega e fala primeiro</span></a></li>
    <li><a href="#command"><strong>Comanda</strong><span>Envia agentes, avalia e replaneia</span></a></li>
    <li><a href="#learn"><strong>Aprende o seu modo</strong><span>Cada correção torna-se uma ordem permanente</span></a></li>
  </ol>
</nav>

## Visão geral

**You give the order. The legion gets it done.** Tenth Legion é um comandante e os agentes que lidera. O comandante é um serviço sempre de serviço num Mac. Observa o que chega, planeia o trabalho, envia os agentes, avalia o que trazem e volta a planear, até a ordem estar cumprida ou precisar de si. O comandante e cada agente são sessões do Claude Code; o encaminhamento, a verificação, os controlos, o escalonamento e a memória à sua volta, bem como as apps, são o que este projeto acrescenta.

{% include svg_figure.liquid name="tenth_legion_team" caption="Uma ordem, três agentes ao mesmo tempo. Cada um trabalha na sua própria pasta de projeto; o comandante avalia cada resultado com uma lista de verificação, devolve o que fica aquém, replaneia e reporta." %}

## 1. Mantém a vigia {#watch}

O comandante não espera que se abra uma janela. Novos e-mails, SMS e iMessages são lidos em cerca de um minuto. Newsletters, promoções e códigos são descartados; do resto recebe a conclusão, o prazo no seu fuso horário e o próximo passo.

Um relatório matinal diz o que merece o seu tempo, o que está a vencer e o que os agentes fizeram durante a noite. As respostas são escritas quando as pede e só saem por sua ordem.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Um chat em que o comandante abre com um relatório matinal, um e-mail urgente e uma tarefa concluída" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Um chat em que o comandante abre com um relatório matinal, um e-mail urgente e uma tarefa concluída" loading="lazy">
  <figcaption>Um dia num só chat: o relatório matinal, um e-mail que não pode esperar e uma tarefa concluída, sempre por iniciativa do comandante. Interface real, dados de demonstração.</figcaption>
</figure>

## 2. Comanda {#command}

Antes de o trabalho começar, a ordem torna-se uma lista de critérios de aceitação. Cada agente trabalha na pasta do projeto a que pertence, segundo as instruções dessa pasta, e os trabalhos independentes correm ao mesmo tempo. Os resultados são avaliados por provas: ficheiros, saídas de comandos, capturas que mostram o estado final. O que fica aquém volta com as falhas indicadas. Após quatro planos sem progresso, o comandante para e diz-lhe o que tentou.

Memória, swap e carga decidem quantos agentes correm ao mesmo tempo, para que o Mac continue seu. Enviar, cancelar, recusar e forçar um push param num controlo que verifica se foi uma ordem sua.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Uma mensagem torna-se dois trabalhos em dois projetos, com um painel que lista cada agente" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Uma mensagem torna-se dois trabalhos em dois projetos, com um painel que lista cada agente" loading="lazy">
  <figcaption>Uma mensagem torna-se dois trabalhos em dois projetos. O painel mostra cada agente, a sua lista de verificação e o que espera por si. Interface real, dados de demonstração.</figcaption>
</figure>

## 3. Aprende o seu modo {#learn}

Uma correção diz-se uma só vez. Fica guardada com a data e passa a ser seguida pelo comandante e por todos os agentes; pode ler, editar e retirar cada uma. Os agentes trabalham nos projetos que já tem, com as apps e os servidores MCP que já usa. As ordens chegam por uma página web, uma app para iPhone, uma app para Mac, Discord, Telegram ou voz, numa só conversa com uma só memória.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Ordens permanentes aprendidas com as correções, cada uma com data e âmbito" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Ordens permanentes aprendidas com as correções, cada uma com data e âmbito" loading="lazy">
  <figcaption>Ordens permanentes aprendidas com as correções, cada uma com a data e onde se aplica. Interface real, dados de demonstração.</figcaption>
</figure>
