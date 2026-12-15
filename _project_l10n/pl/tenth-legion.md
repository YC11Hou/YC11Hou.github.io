---
lang: pl
project: tenth-legion
title: "Tenth Legion: jeden dowódca i agenci, którymi kieruje"
source_hash: f130f4379b53
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Co zbudowałem · kliknij kartę</p>
  <ol>
    <li><a href="#watch"><strong>Trzyma wartę</strong><span>Czyta, co przychodzi, i odzywa się pierwszy</span></a></li>
    <li><a href="#command"><strong>Dowodzi</strong><span>Wysyła agentów, ocenia, planuje ponownie</span></a></li>
    <li><a href="#learn"><strong>Uczy się Twoich zwyczajów</strong><span>Każda poprawka staje się stałym rozkazem</span></a></li>
  </ol>
</nav>

## Przegląd

**You give the order. The legion gets it done.** Tenth Legion to jeden dowódca i agenci, którymi kieruje. Dowódca to usługa pełniąca stały dyżur na Macu. Obserwuje, co przychodzi, planuje pracę, wysyła agentów, ocenia to, co przynoszą, i planuje ponownie, aż rozkaz zostanie wykonany albo będzie Cię potrzebował. Dowódca i każdy agent to sesje Claude Code; trasowanie, sprawdzanie, bramki, harmonogram i pamięć wokół nich oraz aplikacje to wkład tego projektu.

{% include svg_figure.liquid name="tenth_legion_team" caption="Jeden rozkaz, trzech agentów naraz. Każdy pracuje we własnym folderze projektu; dowódca ocenia każdy wynik według listy kontrolnej, odsyła to, co nie wystarcza, planuje ponownie i składa raport." %}

## 1. Trzyma wartę {#watch}

Dowódca nie czeka, aż ktoś otworzy okno. Nowe e-maile, SMS-y i iMessage są czytane w ciągu około minuty. Newslettery, promocje i kody są pomijane; z reszty dostajesz wniosek, termin w Twojej strefie czasowej i następny krok.

Poranny raport mówi, co jest warte Twojego czasu, co ma termin i co agenci zrobili w nocy. Odpowiedzi powstają na Twoją prośbę i wychodzą tylko na Twój rozkaz.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Czat, w którym dowódca zaczyna od porannego raportu, pilnego e-maila i ukończonego zadania" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Czat, w którym dowódca zaczyna od porannego raportu, pilnego e-maila i ukończonego zadania" loading="lazy">
  <figcaption>Dzień w jednym czacie: poranny raport, e-mail, który nie może czekać, i ukończone zadanie, za każdym razem z inicjatywy dowódcy. Prawdziwy interfejs, dane demonstracyjne.</figcaption>
</figure>

## 2. Dowodzi {#command}

Zanim zacznie się praca, rozkaz staje się listą kryteriów odbioru. Każdy agent działa w folderze właściwego projektu, według instrukcji tego folderu, a niezależne zadania biegną równocześnie. Wyniki ocenia się na podstawie dowodów: plików, wyjścia poleceń, zrzutów pokazujących stan końcowy. To, co nie wystarcza, wraca ze wskazanymi brakami. Po czterech planach bez postępu dowódca zatrzymuje się i mówi, czego próbował.

Pamięć, swap i obciążenie decydują, ilu agentów działa naraz, więc Mac pozostaje do Twojej dyspozycji. Wysyłanie, anulowanie, odmowa i force-push zatrzymują się na bramce, która sprawdza, czy padł Twój rozkaz.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Jedna wiadomość staje się dwoma zadaniami w dwóch projektach, obok panel z listą agentów" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Jedna wiadomość staje się dwoma zadaniami w dwóch projektach, obok panel z listą agentów" loading="lazy">
  <figcaption>Jedna wiadomość staje się dwoma zadaniami w dwóch projektach. Panel pokazuje każdego agenta, jego listę kontrolną i to, co czeka na Ciebie. Prawdziwy interfejs, dane demonstracyjne.</figcaption>
</figure>

## 3. Uczy się Twoich zwyczajów {#learn}

Poprawkę mówisz raz. Zostaje zapisana z datą i odtąd stosują ją dowódca i każdy agent; każdą możesz przeczytać, zmienić i wycofać. Agenci pracują w projektach, które już masz, z aplikacjami i serwerami MCP, których już używasz. Rozkazy przychodzą ze strony internetowej, aplikacji na iPhone'a, aplikacji na Maca, Discorda, Telegrama lub głosem, w jednej rozmowie z jedną pamięcią.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Stałe rozkazy wyciągnięte z poprawek, każdy z datą i zakresem" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Stałe rozkazy wyciągnięte z poprawek, każdy z datą i zakresem" loading="lazy">
  <figcaption>Stałe rozkazy wyciągnięte z poprawek, każdy z datą i miejscem zastosowania. Prawdziwy interfejs, dane demonstracyjne.</figcaption>
</figure>
