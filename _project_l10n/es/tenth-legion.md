---
lang: es
project: tenth-legion
title: "Tenth Legion: un comandante y los agentes que dirige"
source_hash: f130f4379b53
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Lo que he construido · haz clic en una tarjeta</p>
  <ol>
    <li><a href="#watch"><strong>Vigila</strong><span>Lee lo que llega y habla primero</span></a></li>
    <li><a href="#command"><strong>Dirige</strong><span>Envía agentes, juzga y replanifica</span></a></li>
    <li><a href="#learn"><strong>Aprende tu manera</strong><span>Cada corrección se vuelve una orden permanente</span></a></li>
  </ol>
</nav>

## Resumen

**You give the order. The legion gets it done.** Tenth Legion es un comandante y los agentes que dirige. El comandante es un servicio siempre de guardia en un Mac. Vigila lo que llega, planifica el trabajo, envía a los agentes, juzga lo que traen y vuelve a planificar, hasta que la orden se cumple o te necesita. El comandante y cada agente son sesiones de Claude Code; el enrutamiento, la verificación, los controles, la planificación y la memoria que los rodean, junto con las apps, son lo que aporta este proyecto.

{% include svg_figure.liquid name="tenth_legion_team" caption="Una orden, tres agentes a la vez. Cada uno trabaja en su propia carpeta de proyecto; el comandante juzga cada resultado con una lista de control, devuelve lo que no basta, replanifica e informa." %}

## 1. Vigila {#watch}

El comandante no espera a que abras una ventana. Los correos, SMS e iMessages nuevos se leen en un minuto aproximadamente. Boletines, promociones y códigos se descartan; del resto recibes la conclusión, el plazo en tu zona horaria y el siguiente paso.

Un informe matinal dice qué merece tu tiempo, qué vence y qué hicieron los agentes durante la noche. Las respuestas se escriben cuando las pides y solo salen con tu orden.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Un chat en el que el comandante abre con un informe matinal, un correo urgente y una tarea terminada" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Un chat en el que el comandante abre con un informe matinal, un correo urgente y una tarea terminada" loading="lazy">
  <figcaption>Un día en un solo chat: el informe matinal, un correo que no puede esperar y una tarea terminada, siempre por iniciativa del comandante. Interfaz real, datos de demostración.</figcaption>
</figure>

## 2. Dirige {#command}

Antes de empezar, la orden se convierte en una lista de criterios de aceptación. Cada agente trabaja en la carpeta de su proyecto, con las instrucciones de esa carpeta, y los trabajos no relacionados avanzan a la vez. Los resultados se juzgan con pruebas: archivos, salidas de comandos, capturas que muestran el estado final. Lo que no basta vuelve con las carencias señaladas. Tras cuatro planes sin avance, el comandante se detiene y te dice qué intentó.

La memoria, el swap y la carga deciden cuántos agentes trabajan a la vez, para que el Mac siga siendo tuyo. Enviar, cancelar, rechazar y forzar un push se detienen en un control que comprueba que lo ordenaste.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Un mensaje se convierte en dos trabajos en dos proyectos, con un panel que lista cada agente" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Un mensaje se convierte en dos trabajos en dos proyectos, con un panel que lista cada agente" loading="lazy">
  <figcaption>Un mensaje se convierte en dos trabajos en dos proyectos. El panel muestra cada agente, su lista de control y lo que espera por ti. Interfaz real, datos de demostración.</figcaption>
</figure>

## 3. Aprende tu manera {#learn}

Una corrección se dice una sola vez. Se guarda con su fecha y desde entonces la siguen el comandante y todos los agentes; puedes leer, editar y retirar cada una. Los agentes trabajan en los proyectos que ya tienes, con las apps y los servidores MCP que ya usas. Las órdenes llegan desde una página web, una app de iPhone, una app de Mac, Discord, Telegram o la voz, en una sola conversación con una sola memoria.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Órdenes permanentes aprendidas de las correcciones, cada una con su fecha y alcance" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Órdenes permanentes aprendidas de las correcciones, cada una con su fecha y alcance" loading="lazy">
  <figcaption>Órdenes permanentes aprendidas de las correcciones, cada una con su fecha y dónde se aplica. Interfaz real, datos de demostración.</figcaption>
</figure>
