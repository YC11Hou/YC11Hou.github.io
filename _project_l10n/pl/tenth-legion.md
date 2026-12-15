---
lang: pl
project: tenth-legion
title: "Tenth Legion: jeden dowódca i agenci, którymi kieruje"
source_hash: 7c2618dc84a3
---

{% include project_code.liquid project="tenth-legion" %}

<nav class="contrib">
  <p>Co zbudowałem · kliknij kartę</p>
  <ol>
    <li><a href="#command"><strong>Dowodzi</strong><span>Jedna wiadomość na wejściu, gotowa praca na wyjściu</span></a></li>
    <li><a href="#initiative"><strong>Przejmuje inicjatywę</strong><span>Pilnuje każdego źródła, pracuje, gdy odpoczywasz</span></a></li>
    <li><a href="#learn"><strong>Uczy się, jak pracujesz</strong><span>Każda poprawka staje się stałym rozkazem</span></a></li>
  </ol>
</nav>

## Przegląd

Każdy agent to sesja Claude Code. Rozdzielanie pracy, jej sprawdzanie, zatrzymywanie ryzykownych działań, harmonogram, pamięć i aplikacje to wkład tego projektu.

{% include svg_figure.liquid name="tenth_legion_team" caption="Jeden rozkaz, trzech agentów naraz. Każdy pracuje we własnym folderze projektu; dowódca ocenia każdy wynik według listy kontrolnej, odsyła to, co nie wystarcza, planuje ponownie i składa raport." %}

## 1. Dowodzi {#command}

Rozmawiasz z dowódcą i z nikim innym. To on prowadzi oba końce pracy.

**Przekazanie.** Opisz, czego chcesz, choćby bardzo ogólnie. Dowódca ustala, do którego projektu to należy, i kieruje agenta do pracy w tym folderze. Nigdy nie szukasz folderu ani nie piszesz promptu. Każdy agent dostaje to samo pięcioczęściowe zlecenie:

| Część | Co zawiera |
| --- | --- |
| Prośba | To, o co prosisz, Twoimi słowami |
| Tło | Co do tego doprowadziło, na podstawie rozmowy |
| Problem | Co jest teraz nie tak lub czego brakuje |
| Cel | Co musi być spełnione, gdy praca jest skończona |
| Zasady | Stałe zasady, których trzyma się każdy agent |

**Nadzór.** Dowódca prowadzi na bieżąco zapis każdego agenta i sprawdza każdy wynik według listy napisanej przed startem. Ocenia na podstawie dowodów: plików, wyjścia poleceń, zrzutów ekranu. To, co nie wystarcza, wraca ze wskazanymi brakami, a przerwane zadanie jest podejmowane na nowo. Dzięki temu długa praca trzyma kurs.

Pamięć, swap i obciążenie decydują, ilu agentów działa naraz, więc Mac pozostaje do Twojej dyspozycji. Wysyłanie, anulowanie, odmowa i force-push zatrzymują się na bramce, która sprawdza, czy padł Twój rozkaz.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/command-light.jpg' | relative_url }}" alt="Jedna wiadomość staje się dwoma zadaniami w dwóch projektach, obok panel z listą agentów" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/command-dark.jpg' | relative_url }}" alt="Jedna wiadomość staje się dwoma zadaniami w dwóch projektach, obok panel z listą agentów" loading="lazy">
  <figcaption>Jedna wiadomość staje się dwoma zadaniami w dwóch projektach. Panel pokazuje każdego agenta, jego listę kontrolną i to, co czeka na Ciebie. Prawdziwy interfejs, dane demonstracyjne.</figcaption>
</figure>

<span id="watch"></span>

## 2. Przejmuje inicjatywę {#initiative}

**Jest na bieżąco.** Nowe e-maile, SMS-y i iMessage są czytane w ciągu około minuty. Co godzinę, poza godzinami ciszy, pełny obchód przechodzi przez pocztę, wiadomości i przypomnienia. Podłącz kolejne źródła przez MCP, dopisz je do codziennego przeglądu, a dołączą do tego samego obchodu. Bez pytania dostajesz wniosek, termin w Twojej strefie czasowej i następny krok.

**Znajduje pracę wartą wykonania.** Gdy Cię nie ma, a Mac ma zapas mocy, wykorzystuje to, czego się nauczył, by wybrać coś dla Ciebie cennego, pracuje nad tym i umieszcza wynik w porannym raporcie. Ta praca pozostaje w jednym odizolowanym folderze: niczego nie wysyła i niczego nie wydaje.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/watch-light.jpg' | relative_url }}" alt="Czat, w którym dowódca zaczyna od porannego raportu, pilnego e-maila i ukończonego zadania" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/watch-dark.jpg' | relative_url }}" alt="Czat, w którym dowódca zaczyna od porannego raportu, pilnego e-maila i ukończonego zadania" loading="lazy">
  <figcaption>Dzień w jednym czacie: poranny raport, e-mail, który nie może czekać, i ukończone zadanie, za każdym razem z inicjatywy dowódcy. Prawdziwy interfejs, dane demonstracyjne.</figcaption>
</figure>

## 3. Uczy się, jak pracujesz {#learn}

Rozwija się na dwa sposoby: przez pamięć i samorozwój.

- **Pamięć** to to, co wie: Twoje preferencje, ważne fakty, wcześniejsze prace i ich wnioski. Wspólna dla każdej rozmowy, urządzenia i agenta.
- **Samorozwój** to to, jak pracuje: ulepsza własne procedury, kontrole i kod, a zmiana zaczyna działać dopiero po przejściu testów.

**Każda Twoja poprawka staje się lekcją.** Sam rozpoznaje poprawkę, zapisuje, co poszło źle, dlaczego i co robić odtąd, a potem decyduje, dokąd trafi lekcja: to, co trzeba zapamiętać, trafia do pamięci, a to, co trzeba robić inaczej, do samorozwoju. Nie powinno być trzeba mówić tego dwa razy.

Każdy wpis możesz przeczytać, zmienić lub wyłączyć. Agenci pracują w projektach, które już masz, z Twoimi aplikacjami i serwerami MCP. Rozkazy mogą przychodzić z sieci, aplikacji na iPhone'a, aplikacji na Maca, Discorda, Telegrama lub głosem, a wszystkie korzystają z jednej pamięci.

<figure class="fig">
  <img class="only-light" src="{{ '/assets/img/tenth-legion/learn-light.jpg' | relative_url }}" alt="Stałe rozkazy wyciągnięte z poprawek, każdy z datą i zakresem" loading="lazy">
  <img class="only-dark" src="{{ '/assets/img/tenth-legion/learn-dark.jpg' | relative_url }}" alt="Stałe rozkazy wyciągnięte z poprawek, każdy z datą i zakresem" loading="lazy">
  <figcaption>Stałe rozkazy wyciągnięte z poprawek, każdy z datą i miejscem zastosowania. Prawdziwy interfejs, dane demonstracyjne.</figcaption>
</figure>
