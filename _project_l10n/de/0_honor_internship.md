---
lang: de
project: 0_honor_internship
title: "Honor-Humanoid: RL auf dem realen Roboter für VLA"
source_hash: ef752c57d91a
---

Arbeit am selbstentwickelten **humanoiden Roboter** von Honor: Teleoperations-Datenerfassung, Wiedergabe, Training und Einsatz auf dem Roboter sowie algorithmische Forschung zu **RL auf dem realen Roboter** für **Vision-Language-Action-Modelle (VLA)** bei eigens definierten Manipulationsaufgaben.

<nav class="contrib">
  <p>Meine Beiträge · Karte anklicken, um zu springen</p>
  <ol>
    <li><a href="#loop"><strong>End-to-End-VLA-Pipeline</strong><span>Erfassen → Trainieren → Einsetzen, Labor von Grund auf aufgebaut</span></a></li>
    <li><a href="#data-design"><strong>Design der Offline-Daten</strong><span>4 Kategorien: Verfolgen + Wiederherstellen</span></a></li>
    <li><a href="#infra"><strong>Trainingsinfrastruktur mit menschlicher Übernahme</strong><span>Übernahme · Actor–Learner–Robot-Schleife · neue Aufgabe ≈ 0 % → 50 %+</span></a></li>
    <li><a href="#algorithms"><strong>RL-Algorithmen für den realen Roboter</strong><span>RECAP · RAPID · Loco-Manipulation</span></a></li>
    <li><a href="#reward"><strong>Reward &amp; Offline-Nachtraining</strong><span>Erfolgsklassifikator: 98,7 % Genauigkeit pro Frame</span></a></li>
    <li><a href="#debugging"><strong>Debugging am realen Roboter</strong><span>6 Fehler, jeder mit einer Sonde gefunden</span></a></li>
  </ol>
</nav>

## Demos

### Inferenz auf dem Roboter unter Störungen

<div class="ratio-16x9" style="margin-bottom: 1rem;">
  <video controls preload="metadata" poster="{{ '/assets/video/honor/inference_demo_poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/honor/inference_demo.mp4' | relative_url }}" type="video/mp4">
  </video>
</div>

Autonome Pick-and-Place-Durchläufe auf dem realen Roboter, während das Objekt (links) und der Zielkorb (rechts) mitten in der Episode verschoben werden – die Policy verfolgt sie erneut und schließt die Aufgabe ab. Die Hand hört nie auf, sich zu bewegen, und die Policy wartet nie, bis das Objekt zur Ruhe kommt: Gelernt wurden visuelles Tracking und Störungsunterdrückung, nicht eine einzelne Pick-and-Place-Trajektorie.

### Datendesign für Robustheit

<div class="ratio-16x9" style="margin-bottom: 1rem;">
  <video controls preload="metadata" poster="{{ '/assets/video/honor/data_design_poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/honor/data_design.mp4' | relative_url }}" type="video/mp4">
  </video>
</div>

Vier Kategorien teleoperierter Demonstrationen: Standarddemonstrationen, Störungen in der Greifphase, Störungen in der Ablagephase und Wiederherstellung aus fehlgeschlagenen Greifzuständen – so gestaltet, dass die Policy lernt, sich zu erholen, und nicht bloß zu wiederholen.

### SFT auf dem realen Roboter: vorher vs. nachher

<div class="ratio-16x9" style="margin-bottom: 1rem;">
  <video controls preload="metadata" poster="{{ '/assets/video/honor/online_sft_compare_poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/honor/online_sft_compare.mp4' | relative_url }}" type="video/mp4">
  </video>
</div>

Eine Aufgabe, die die offline trainierte Policy nicht beherrschte, wird über die Lernschleife auf dem realen Roboter erlernt – die Daten der menschlichen Übernahme fließen zurück ins Training, und der Übernahmeanteil sinkt, sobald neue Checkpoints ausgeliefert werden.

## 1. End-to-End-VLA-Pipeline {#loop}

Das Labor in Shanghai wurde nach meinem Eintritt von Grund auf aufgebaut: Roboterkonfiguration, zwei Teleoperations-Aufbauten (Pico VR und Motion Capture), Schulung der Bediener für die Datenerfassung und die Trainingspipeline. Die Aufgabe ist Pick-and-Place (Flasche → Korb) mit einer einzigen festen Anweisung.

{% include svg_figure.liquid name="honor_pipeline" caption="End-to-End-Pipeline auf dem realen Roboter. GR00T N1.7 (3B) wird mit eingefrorenem Vision-Language-Backbone nachtrainiert; die 37-D-Aktion wird aus einem 115-D-Roboterzustand ausgewählt. Es gibt keinen Validierungssatz, daher werden Checkpoints alle 2K Schritte gespeichert und anhand von Rollouts auf dem Roboter ausgewählt; der Loss flacht nach etwa 15K Schritten ab." %}

{% include svg_figure.liquid name="honor_chunk" caption="Übergabe von Action Chunks bei der Inferenz. Der nächste Chunk wird angefordert, solange noch 15 Schritte übrig sind; während der Inferenz veraltete Aktionen werden verworfen und die Überlappung wird linear übergeblendet, sodass der Roboter zwischen den Chunks nicht ruckelt." %}

**Auf dem Roboter** scheitert die Ablagephase fast nie – die Policy hält Schritt, selbst wenn der Korb schnell gezogen wird. Fehlgriffe korrelieren mit der Objektposition; das ließ sich auf die Daten zurückführen (feste Standposition, keine lokale Bewegung während der Erfassung, sodass das Modell kein Gefühl für Distanz entwickelt), nicht auf die Genauigkeit des Arms. Ergebnis: Das Labor erhielt eine eigene Iterationsschleife „erfassen → feintunen → auf dem Roboter validieren“, statt auf extern gelieferte Modelle angewiesen zu sein.

## 2. Design der Offline-Daten {#data-design}

**Warum vier Datenkategorien.** Die Kategorien ①–③ (Standard, Störung in der Greifphase, Störung in der Ablagephase) bringen der Policy bei, ein sich bewegendes Objekt oder einen Behälter zu _verfolgen_. Kategorie ④ bringt ihr bei, sich zu _erholen_: Ausgehend von der Schwebepose unmittelbar nach einem verfehlten Griff senkt die Demonstration die Hand ab, greift erneut und legt ab. Ohne sie bemerkt die Policy oft nicht, dass der Griff fehlgeschlagen ist – sie hebt eine leere Hand, fährt zum Korb und „legt“ nichts ab. Die vier Kategorien sind ungefähr ausgewogen; die Robustheit in der obigen Demo stammt aus diesem Datendesign, nicht aus Hyperparameter-Tuning.

## 3. Trainingsinfrastruktur für den realen Roboter mit menschlicher Übernahme {#infra}

### 3.1 Menschliche Übernahme und interventionsgetriebene Datenpipeline {#takeover}

<div class="ratio-16x9" style="margin-bottom: 1rem;">
  <video controls preload="metadata" poster="{{ '/assets/video/honor/takeover_demo_poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/honor/takeover_demo.mp4' | relative_url }}" type="video/mp4">
  </video>
</div>
<p class="caption">Ein Teleoperator übernimmt mitten in der Episode und gibt die Kontrolle wieder ab (3-fache Geschwindigkeit, ohne Ton).</p>

**Sanfte menschliche Übernahme.** Lernen auf dem realen Roboter setzt voraus, dass ein Mensch jederzeit übernehmen kann, ohne dass der Roboter ruckartig springt. Bei der Übernahme wird das VLA-Command-Topic auf das Teleoperations-Topic umgeleitet, und der Regler gibt ein _Inkrement_ auf der letzten VLA-Aktion aus statt der absoluten Gelenkwinkel des Teleoperators.

{% include svg_figure.liquid name="honor_fsm" caption="Zustandsautomat für das Umschalten und die Ausgaberegel bei der Übernahme. Übernahmen werden ebenfalls in die Daten geschrieben, sodass jede Episode weiß, welche Frames vom Menschen stammen." %}

**Interventionsgetriebene Datenpipeline.** Jede Episode wird gespeichert, und der Bediener kann den Erfolgsklassifikator nur nach unten überstimmen, nie einen Fehlschlag zum Erfolg hochstufen; Entscheidungen des Klassifikators sowie Statistiken zu falsch positiven/negativen Fällen werden mitprotokolliert. Der Puffer ist ein beschränkter numpy-Ringpuffer mit Erfolgs-/Fehlschlag-Buckets, Soft-Delete-FIFO und gewichtetem Sampling (PER-Importance-Korrektur), und ein HTTP-Review-Endpunkt erlaubt es, jede Episode zu prüfen, bevor sie das Training erreicht. In einer weiteren Runde gelangten 127 von 138 erfassten Episoden als Erfolge in den Puffer (11 vollständig autonom, 116 mit Übernahme-Demonstrationen).

{% include svg_figure.liquid name="honor_datapipe" caption="Vom Roboter zum Learner: Jede Episode, auch Fehlschläge, wird aufgezeichnet, bewertet und hochgeladen; der Learner sortiert Episoden nach Ergebnis in Buckets. Unten: Zusammensetzung einer Runde von Daten vom realen Roboter (142–416 Frames pro Episode)." %}

### 3.2 Verteilte Lernschleife auf dem realen Roboter {#online-loop}

**Die Hi-ORS-Rejection-Sampling-Schleife reproduziert und von π0 + Dobot-Arm auf GR00T N1.7 + Humanoid portiert.** Drei Rechner laufen gleichzeitig.

{% include svg_figure.liquid name="honor_arch" caption="Actor–Learner–Robot-Architektur. Der Actor führt die Policy auf dem Roboter aus, nur erfolgreiche Episoden erreichen den Learner, und der Learner schickt die trainierbaren Gewichte alle 1.000 Schritte an den Actor zurück." %}

{% include svg_figure.liquid name="honor_gates" caption="Schranken, bevor eine Episode ins Training gelangt. Der Erfolgsklassifikator ist ein ResNet18 auf einem einzelnen Frame der linken Kamera mit einem Ein-Logit-Kopf, trainiert mit BCE + pos_weight auf 572 Episoden (Split auf Episodenebene, Online-Augmentierung, Labels automatisch aus Greifersignalen abgeleitet; F1 auf Frame-Ebene 0,976). Er rastet erst nach 20 aufeinanderfolgenden Frames über 0,8 ein – diese Hysterese wurde nach der ersten Sitzung auf dem realen Roboter ergänzt, in der der Klassifikator binnen 1–2 s Erfolg meldete und falsch positive Fälle den Puffer füllten. Ankerdemonstrationen der Basisdaten in jedem Batch schützen vor Vergessen." %}

### 3.3 SFT-Ergebnisse auf dem realen Roboter: eine neue Aufgabe von ≈ 0 % auf 50 %+ in ~140 Episoden {#results}

Wenn die Policy stockt, übernimmt der Bediener per Pico; die Übernahmedaten fließen direkt in den Learner, und der Übernahmeanteil dient als Live-Metrik. **Szene 1** verschiebt die Flasche nach rechts, wo die Offline-Daten spärlich sind. **Szene 2** vertauscht das gesamte Layout links–rechts (Korb links, Flasche rechts) – das exakte Gegenteil aller Offline-Daten –, sodass die Offline-SFT-Baseline bei ≈ 0 % liegt.

{% include svg_figure.liquid name="honor_curve" caption="Anteil teleoperierter Schritte pro Episode während des SFT auf dem realen Roboter, mit den an den Actor ausgelieferten Checkpoints. Auf jedes Checkpoint-Update folgt ein Rückgang der Übernahmen; der Anstieg um Episode 86 ist der Wechsel zu Szene 2. In der Testphase (Checkpoints 5000–7000) sinkt der Übernahmeanteil auf 18,8 %." %}

<div style="overflow-x: auto; margin: 1em 0;">
<table>
  <thead><tr><th>Szene</th><th>Änderung ggü. Offline-Daten</th><th>Episoden</th><th>Offline-SFT</th><th>Nach SFT auf dem realen Roboter</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Flasche rechts (in Offline-Daten spärlich)</td><td>20</td><td>nicht gemessen</td><td><strong>55.0%</strong></td></tr>
    <tr><td>2</td><td>Korb links, Flasche rechts (Layout gespiegelt)</td><td>12</td><td>≈ 0%</td><td><strong>50.0%</strong></td></tr>
  </tbody>
</table>
</div>

Vollständig autonome Erfolgsrate. Warum ein eingefrorenes Backbone das gespiegelte Layout dennoch lernen kann: Der Fehlermodus war _gar keine Bewegung_ statt einer Bewegung in die falsche Richtung – das visuelle Verständnis war intakt, nur die Abbildung auf Aktionen fehlte.

## 4. RL-Algorithmen für den realen Roboter {#algorithms}

### 4.1 Advantage-konditioniertes Training im Stil von RECAP {#recap}

Rejection Sampling ist der binäre Spezialfall des Advantage: jeden Erfolg behalten, jeden Fehlschlag verwerfen. **Das Advantage-Labeling von π0.6 RECAP (wie in RLinf) auf GR00T N1.7 portiert**, sodass _alle_ Daten genutzt werden, mit „gut vs. schlecht“ als Eingabebedingung statt als Filter – Fehlschlag-Episoden werden zu negativen Beispielen statt zu Abfall.

{% include svg_figure.liquid name="honor_recap" caption="Pipeline im RECAP-Stil. Die Fehlschlagstrafe c_fail = 1000 übersteigt die Differenz zwischen dem längsten Erfolg (1.000 Frames) und dem kürzesten Fehlschlag (57 Frames), sodass jeder Fehlschlag unter jedem Erfolg rangiert. n = 20 Schritte entsprechen dem 1-s-Horizont des Papers bei 20 Hz. Negative Beispiele formen nur den unkonditionierten CFG-Zweig." %}

{% include svg_figure.liquid name="honor_value_net" caption="Value-Netz. Das GR00T-Backbone bleibt eingefroren und erhält keinen Gradienten; Bild- und Text-Tokens werden getrennt per Mittelwert gepoolt, weil Bild-Tokens die Text-Tokens bei Weitem überwiegen und ein einzelner Mittelwert die Sprachkonditionierung verwässern würde. RLinf hängt ein lernbares CLS-Token an und nutzt einen einzelnen linearen Kopf; das GR00T-Backbone akzeptiert keine zusätzlichen Eingabe-Embeddings, daher poolen wir stattdessen und ergänzen eine Hidden-Schicht. Die Skizze der Atomverteilung ist illustrativ." %}

Bis V bereit ist, dienen regelbasierte Labels als Fallback: alle Erfolgs-Frames positiv, autonome Frames von Fehlschlägen negativ, und die 20 Frames vor jeder Übernahme werden als negativ überschrieben. Das Value-Netz wird separat trainiert und nur akzeptiert, wenn Spearman ρ auf zurückgehaltenen Episoden (jede 10. Episode) 0,55 übersteigt: Der Probelauf erreichte ρ = 0,647 (Plateau 0,59) bei einem Loss von 4,52 → 0,76, während eine Kontrolle mit permutierten Labels bei einem absoluten ρ ≤ 0,26 blieb und das Kriterium verfehlte – das Kriterium ist also aussagekräftig. Die Übereinstimmung zwischen V-basierten und regelbasierten Labels lag nur bei 0,31, das Value-Netz bleibt also der Engpass, und der A/B-Vergleich auf dem realen Roboter wurde nicht abgeschlossen.

### 4.2 RAPID: schnelle Anpassung im Rauschraum {#rapid}

**RAPID** (_Rapid Adaptation from Physical Interventions via Diffusion-noise_), im Geiste von DSRL: Das Training eines neuen Checkpoints braucht Zeit, und bis er ankommt, kann der Roboter die Aufgabe weiterhin nicht. RAPID lässt die VLA-Gewichte eingefroren und ersetzt nur das Anfangsrauschen des Flow Matching, sodass eine Korrektur, die der Mensch gerade vorgenommen hat, beim nächsten Auftreten eines ähnlichen Zustands wiederverwendet werden kann. Es wurde Ende August in die Inferenz auf dem Roboter eingebunden.

{% include svg_figure.liquid name="honor_rapid" caption="RAPID. Offline werden menschliche Korrekturen durch die eingefrorene Policy in das Anfangsrauschen invertiert, das sie reproduziert (64 feine Schritte; 4-Schritt-Euler ist zu grob), und in einem nach Beobachtung indizierten Speicher abgelegt. Beim Einsatz wird das abgerufene Rauschen vor dem normalen Flow-Matching-Sampling sphärisch mit Gauß-Rauschen interpoliert." %}

{% include svg_figure.liquid name="honor_dsbc_net" caption="DSBC-Rauschnetz. Ein kleines MLP bildet den Abrufschlüssel direkt auf das Anfangsrauschen ab und ersetzt die Nächste-Nachbarn-Suche; das VLA selbst bleibt eingefroren. H ist der 40-Schritte-Aktionshorizont des GR00T-Aktionskopfs (30 Schritte werden pro Inferenz ausgeführt); D ist dessen Aktionsdimension." %}

{% include svg_figure.liquid name="honor_rapid_chart" caption="Offline-Validierung auf 24 Übernahme-Episoden einer Zählaufgabe. DSBC liegt bei jedem K vorn (54,9–57,0); der Speicherabruf erreicht bei K = 1–2 nur 20 und bei K ≥ 4 45–49; Partial Noising bleibt konstant bei 37; memory_delta liegt unter 8. Die Metrik ist der DTW-Gewinn, nicht die Erfolgsrate auf dem realen Roboter." %}

Das Audit war **vorab registriert**: Audit PASS; Reversal CONDITIONAL (Rekonstruktionsfehler 0,232, innerhalb von 0,10–0,30); Spread nach einem erneuten Lauf auf fragil herabgestuft; Transfer PASS (p ≈ 1e-21). Unter diesen Kriterien wurde die Behauptung „Abruf gewinnt bei K < 10“ **verworfen** – das Versuchsdesign widerlegte meine eigene Hypothese –, und das System konvergierte auf DSBC als Hauptpfad mit Speicherabruf als optionalem Front-End. Als nächste Schritte standen an: DSBC in die Policy zu destillieren, Speichereinträge sanft auszumustern und es an RL auf dem realen Roboter anzubinden.

### 4.3 Erweiterung auf Loco-Manipulation {#loco}

<div class="ratio-16x9" style="margin-bottom: 1rem;">
  <video controls preload="metadata" poster="{{ '/assets/video/honor/locomanip_demo_poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/honor/locomanip_demo.mp4' | relative_url }}" type="video/mp4">
  </video>
</div>
<p class="caption">Der Humanoide geht autonom zu einem Tresen und greift eine Flasche – 7 Clips vom realen Roboter, 5-fache Geschwindigkeit, ohne Ton; gelbe Bodenmarkierungen sind Referenzen für den Laufweg.</p>

Der gesamte Stack – Übernahme, Lernschleife auf dem realen Roboter, RECAP und RAPID – ließ sich vom Pick-and-Place auf dem Tisch ohne Neuschreiben auf eine Aufgabe mit Laufen übertragen.

<div style="overflow-x: auto; margin: 1em 0;">
<table>
  <thead><tr><th>Loco-Manipulation-Daten</th><th>Wert</th></tr></thead>
  <tbody>
    <tr><td>Erfasste Lauf-Episoden</td><td>507 Episoden · 181K Frames</td></tr>
    <tr><td>Behalten nach 6 Auswahlkriterien</td><td>326 Episoden</td></tr>
    <tr><td>Zusammengeführter Trainingssatz</td><td><strong>848 Episoden · 306K Frames (+71 %)</strong></td></tr>
    <tr><td>Median der Weglänge pro Episode</td><td>0,32 m → <strong>3,2 m</strong></td></tr>
  </tbody>
</table>
</div>

**Ehrlich zu den Metriken:** Für die SFT-Stufe auf dem realen Roboter liegen vollständige Zahlen vor (55 % / 50 %). Nach dem Wechsel zur Loco-Aufgabe waren alle Komponenten implementiert und eingebunden, doch es wurde keine Verbesserung auf Metrikebene erzielt: Der damalige Reifegrad von Ganzkörper-Hardware und Lokomotions-Stack erlaubte keine systematische Evaluation auf dem realen Roboter.

## 5. Reward-Signal und Offline-Nachtraining {#reward}

RL auf dem realen Roboter braucht für jede Episode einen Schiedsrichter und einen Weg, den nächsten Algorithmus zu testen, ohne den Roboter zu belegen. Ich habe beides gebaut.

### 5.1 Der Erfolgsklassifikator als Reward {#reward-classifier}

Jeder Reward in der obigen Schleife stammt von einem Einzelbild-Klassifikator, den ich trainiert habe: Liegt die Flasche im Korb oder nicht? Die Labels wurden automatisch aus dem Greifersignal abgeleitet, sodass 572 Episoden keine manuelle Annotation brauchten. Auf 52 zurückgehaltenen Episoden meldet er den Erfolg etwa 1,5 Frames nach dem Ereignis, und die Erkennung verschlechterte sich unter neun Arten von Bildstörungen nicht.

<figure class="fig">
  <img src="{{ '/assets/img/honor_reward_stages.jpg' | relative_url }}" alt="Drei Phasen der Aufgabe: vor dem Greifen, die Flasche wird von einer Person verschoben, die Hand über dem Korb" loading="lazy" width="1464" height="440">
  <figcaption>Was der Klassifikator unterscheiden muss: vor dem Greifen, die mitten in der Episode verschobene Flasche und das Loslassen über dem Korb. Außenansicht zur Veranschaulichung; der Klassifikator selbst sieht die Kopfkamera des Roboters.</figcaption>
</figure>

<div style="overflow-x: auto; margin: 1em 0;">
<table>
  <thead><tr><th>52 zurückgehaltene Episoden</th><th>Ergebnis</th></tr></thead>
  <tbody>
    <tr><td>Genauigkeit pro Frame / F1</td><td><strong>98,7 % / 0,976</strong></td></tr>
    <tr><td>Erkannte Erfolge</td><td>47 / 49</td></tr>
    <tr><td>Abgelehnte Fehlschläge und Störobjekte</td><td>3 / 3</td></tr>
  </tbody>
</table>
</div>

Die erste Sitzung am realen Roboter zeigte dann Fehlalarme, die kein Offline-Wert verraten hatte; daraus entstanden die Hysterese über 20 Frames (§3.2) und die Prüfung in Abschnitt 6.

### 5.2 Nachtraining aus aufgezeichneten Roboterdaten {#offline-retraining}

Jede Episode wird gespeichert, sodass sich eine Trainingsrunde ohne Roboter wiederholen lässt. Die Offline-Pipeline schickt aufgezeichnete Episoden durch denselben Upload-Kanal wie der reale Roboter und lässt den Kern des Learners unverändert: Online- und Offline-Training teilen sich einen Codepfad.

Geprüft wurde mit 38 archivierten Episoden (24 Erfolge, 14 Fehlschläge; 28.625 Frames). Ihre Einsortierung stimmte Frame für Frame mit den Logs überein, und nach 2.000 Trainingsschritten war der exportierte Checkpoint bitgenau identisch mit den trainierten Parametern. Das validiert die Pipeline, nicht einen Gewinn der Policy: Für diesen Checkpoint gibt es keine Erfolgsquote am realen Roboter. Der Nutzen: eine vollständige Versuchsrunde zu Algorithmus, Sampling oder Datenmischung ohne Roboterzeit und ohne Bediener.

## 6. Debugging am realen Roboter {#debugging}

Keiner dieser Fehler ließ sich durch Code-Review offline finden – sie traten erst in langen Läufen auf dem realen Roboter zutage, und jeder wurde mit einer Sonde oder einer quantitativen Metrik lokalisiert.

<div style="overflow-x: auto; margin: 1em 0;">
<table>
  <thead><tr><th>Symptom</th><th>Sonde / Beleg</th><th>Ursache → Behebung</th></tr></thead>
  <tbody>
    <tr><td>Generalisierung driftet nach dem Feintuning</td><td>Held-out-Loss 0,0048 → 0,0222 bei Schritt 2000 (×4,6); Kosinus der Aktionsrichtung 0,995 → 0,979 → 0,961</td><td>Der Mixer der Basisdaten las mp4 als BGR, während der eingefrorene Vision-Tower RGB erwartet – das halbe Gradientenbudget lernte Rauschen; mit einem Standardwert behoben. Die Anker deckten nur 29 Episoden (5,6 %) ab → Basispuffer vergrößern</td></tr>
    <tr><td>Puffer füllt sich mit falschen Erfolgen</td><td>Episoden rasteten nach 24 und 29 Schritten auf „Erfolg“ ein; der Learner trainierte 1.000+ Schritte darauf</td><td>Einrasten und Zurücksetzen teilten sich eine Schwelle von 0,5, keine Hysterese → Einrasten bei p &gt; 0,8 × 20 Frames, Zurücksetzen bei p ≤ 0,3 × 3 Frames. Ein später nicht zurückgesetztes Objekt erzeugte 2.536 Müll-Schritte über 11 Episoden – knapp über der Trainingsschwelle von 2.500 Schritten: ab der ersten Sitzung Frame für Frame prüfen</td></tr>
    <tr><td>Verhalten unterscheidet sich zwischen Training, Einsatz und RL</td><td>Feldweiser Vergleich der Beobachtungen über die drei Pipelines</td><td>DDS-Typ des Greifers, eine kopfstehende Kamera, Initialisierung der Handposition, Indizierung der Kopfposition → Korrekturliste mit 9 Punkten</td></tr>
    <tr><td>Roboter dreht sich zu Beginn der Episode</td><td>Zufällige Drehung von 6–28° beim Start; Median der Gierdrift 31° zwischen Chunks in Bewegung</td><td>Veralteter Gier-Anker + vollständiges Neuverankern bei jedem Chunk → Ratenbegrenzung von 3°/Chunk mit einer Obergrenze von 20°; 6 Validierungsläufe: Verankerungsfehler 0,0°, Drehung in der ersten Sekunde ≤ 1,6°</td></tr>
    <tr><td>Veraltete Kamerabilder</td><td>47 % doppelte aufeinanderfolgende Frames in 77 von 83 Episoden; Quelle 61 Hz, Dekodierung 54,9 Hz, effektiv ≈ 10,6 Hz unter Last</td><td>Beobachtbarkeit der Frame-Aktualität ergänzt</td></tr>
    <tr><td>„Das Modell bewegt sich nicht“</td><td>Trainer-Client blockierte in Wiederholungsversuchen</td><td>Nicht übereinstimmende Ports von Actor / Learner. Lehre: Jedes „das Modell bewegt sich nicht“ ist zuerst eine Kommunikations- oder Beobachtungsprüfung, dann eine Gewichtsprüfung</td></tr>
  </tbody>
</table>
</div>
