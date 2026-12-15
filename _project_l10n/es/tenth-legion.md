---
lang: es
project: tenth-legion
title: "Tenth Legion: un comandante y los agentes que dirige"
source_hash: 7c2618dc84a3
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Lo que he construido · haz clic en una tarjeta</p>
  <ol>
    <li><a href="#command"><strong>Dirige</strong><span>Entra un mensaje, sale el trabajo terminado</span></a></li>
    <li><a href="#initiative"><strong>Toma la iniciativa</strong><span>Vigila cada fuente y trabaja mientras descansas</span></a></li>
    <li><a href="#learn"><strong>Aprende cómo trabajas</strong><span>Cada corrección se vuelve una orden permanente</span></a></li>
  </ol>
</nav>

## Resumen

Cada agente es una sesión de Claude Code. Repartir el trabajo, revisarlo, frenar las acciones arriesgadas, la planificación, la memoria y las apps son lo que aporta este proyecto.

{% include svg_figure.liquid name="tenth_legion_team" caption="Una orden, tres agentes a la vez. Cada uno trabaja en su propia carpeta de proyecto; el comandante juzga cada resultado con una lista de control, devuelve lo que no basta, replanifica e informa." %}

## 1. Dirige {#command}

Hablas con el comandante y con nadie más. Él lleva los dos extremos del trabajo.

**Traspaso.** Describe lo que quieres, tan a grandes rasgos como quieras. El comandante determina a qué proyecto pertenece y pone a un agente a trabajar en esa carpeta. Nunca buscas la carpeta ni escribes un prompt. Cada agente recibe el mismo encargo en cinco partes:

| Parte | Qué contiene |
| --- | --- |
| Petición | Lo que pediste, con tus propias palabras |
| Contexto | Lo que llevó a ello, tomado de la conversación |
| Problema | Lo que falla o falta ahora mismo |
| Objetivo | Lo que debe cumplirse cuando el trabajo esté hecho |
| Reglas | Las reglas permanentes que sigue cada agente |

**Supervisión.** El comandante lleva un registro en vivo de cada agente y comprueba cada resultado con una lista escrita antes de empezar. Juzga con pruebas: archivos, salidas de comandos, capturas. Lo que no basta vuelve con las carencias señaladas, y un trabajo que quedó cortado se retoma. Eso es lo que mantiene encaminado un trabajo largo.

La memoria, el swap y la carga deciden cuántos agentes trabajan a la vez, para que el Mac siga siendo tuyo. Enviar, cancelar, rechazar y forzar un push se detienen en un control que comprueba que lo ordenaste.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Un mensaje se convierte en dos trabajos en dos proyectos, con un panel que lista cada agente" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Un mensaje se convierte en dos trabajos en dos proyectos, con un panel que lista cada agente" loading="lazy">
  <figcaption>Un mensaje se convierte en dos trabajos en dos proyectos. El panel muestra cada agente, su lista de control y lo que espera por ti. Interfaz real, datos de demostración.</figcaption>
</figure>

<span id="watch"></span>

## 2. Toma la iniciativa {#initiative}

**Se mantiene informado.** Los correos, SMS e iMessages nuevos se leen en un minuto aproximadamente. Cada hora, fuera del horario de silencio, una ronda completa recorre el correo, los mensajes y los recordatorios. Conecta más fuentes mediante MCP, añádelas a la revisión diaria y se suman a la misma ronda. Recibes la conclusión, el plazo en tu zona horaria y el siguiente paso, sin preguntar.

**Encuentra trabajo que vale la pena.** Cuando no estás y el Mac tiene margen, usa lo que ha aprendido para elegir algo valioso para ti, trabaja en ello y deja el resultado en tu informe matinal. Este trabajo se queda en una carpeta aislada: no envía nada ni gasta nada.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Un chat en el que el comandante abre con un informe matinal, un correo urgente y una tarea terminada" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Un chat en el que el comandante abre con un informe matinal, un correo urgente y una tarea terminada" loading="lazy">
  <figcaption>Un día en un solo chat: el informe matinal, un correo que no puede esperar y una tarea terminada, siempre por iniciativa del comandante. Interfaz real, datos de demostración.</figcaption>
</figure>

## 3. Aprende cómo trabajas {#learn}

Crece de dos maneras: memoria y autoevolución.

- **La memoria** es lo que sabe: tus preferencias, los datos importantes, el trabajo anterior y sus conclusiones. Cada conversación, dispositivo y agente la comparte.
- **La autoevolución** es cómo trabaja: mejora sus propios procesos, comprobaciones y código, y un cambio solo entra en vigor cuando las pruebas se superan.

**Cada corrección que haces se convierte en una lección.** Reconoce la corrección por sí mismo, anota qué falló, por qué y qué hacer a partir de ahora, y luego decide adónde va la lección: lo que hay que recordar va a la memoria, lo que hay que hacer de otro modo va a la autoevolución. No deberías tener que decirlo dos veces.

Puedes leer, editar o desactivar cada entrada. Los agentes trabajan en los proyectos que ya tienes, con tus propias apps y servidores MCP. Las órdenes pueden llegar desde la web, la app de iPhone, la app de Mac, Discord, Telegram o la voz, y todas comparten una sola memoria.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Órdenes permanentes aprendidas de las correcciones, cada una con su fecha y alcance" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Órdenes permanentes aprendidas de las correcciones, cada una con su fecha y alcance" loading="lazy">
  <figcaption>Órdenes permanentes aprendidas de las correcciones, cada una con su fecha y dónde se aplica. Interfaz real, datos de demostración.</figcaption>
</figure>
