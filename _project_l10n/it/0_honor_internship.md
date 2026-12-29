---
lang: it
project: 0_honor_internship
title: "Honor Humanoid: RL su robot reale per VLA"
source_hash: ef752c57d91a
---

Lavoro sul **robot umanoide** sviluppato internamente da Honor: raccolta dati in teleoperazione, replay, addestramento e deployment sul robot, insieme alla ricerca su algoritmi di **RL su robot reale** per modelli **Vision-Language-Action (VLA)** su task di manipolazione personalizzati.

<nav class="contrib">
  <p>Cosa ho fatto · clicca su una scheda per saltare alla sezione</p>
  <ol>
    <li><a href="#loop"><strong>Pipeline VLA end-to-end</strong><span>Raccolta → addestramento → deployment, laboratorio costruito da zero</span></a></li>
    <li><a href="#data-design"><strong>Progettazione dei dati offline</strong><span>4 categorie: tracking + recupero</span></a></li>
    <li><a href="#infra"><strong>Infrastruttura di addestramento con takeover umano</strong><span>Takeover · ciclo Actor–Learner–Robot · nuovo task ≈ 0% → 50%+</span></a></li>
    <li><a href="#algorithms"><strong>Algoritmi di RL su robot reale</strong><span>RECAP · RAPID · loco-manipolazione</span></a></li>
    <li><a href="#reward"><strong>Ricompensa e riaddestramento offline</strong><span>Classificatore di successo: 98,7% di accuratezza per frame</span></a></li>
    <li><a href="#debugging"><strong>Debugging su robot reale</strong><span>6 bug, ciascuno individuato con una sonda</span></a></li>
  </ol>
</nav>

## Demo

### Inferenza on-robot sotto perturbazioni

<div class="ratio-16x9" style="margin-bottom: 1rem;">
  <video controls preload="metadata" poster="{{ '/assets/video/honor/inference_demo_poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/honor/inference_demo.mp4' | relative_url }}" type="video/mp4">
  </video>
</div>

Rollout autonomi di pick-and-place sul robot reale mentre l'oggetto (a sinistra) e il cestino di destinazione (a destra) vengono spostati durante l'episodio: la policy riprende il tracking e completa il task. La mano non si ferma mai e la policy non aspetta che l'oggetto si assesti: ciò che ha appreso è il tracking visivo e la reiezione dei disturbi, non una singola traiettoria di pick-and-place.

### Progettazione dei dati per la robustezza

<div class="ratio-16x9" style="margin-bottom: 1rem;">
  <video controls preload="metadata" poster="{{ '/assets/video/honor/data_design_poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/honor/data_design.mp4' | relative_url }}" type="video/mp4">
  </video>
</div>

Quattro categorie di dimostrazioni teleoperate: dimostrazioni standard, perturbazioni durante la fase di presa, perturbazioni durante la fase di deposito e recupero da stati di presa fallita, progettate perché la policy impari a recuperare, non solo a ripetere.

### SFT su robot reale: prima e dopo

<div class="ratio-16x9" style="margin-bottom: 1rem;">
  <video controls preload="metadata" poster="{{ '/assets/video/honor/online_sft_compare_poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/honor/online_sft_compare.mp4' | relative_url }}" type="video/mp4">
  </video>
</div>

Un task che la policy addestrata offline non riusciva a eseguire viene appreso sul robot attraverso il ciclo di apprendimento su robot reale: i dati del takeover umano rifluiscono nell'addestramento e la quota di takeover cala man mano che vengono distribuiti nuovi checkpoint.

## 1. Pipeline VLA end-to-end {#loop}

Il laboratorio di Shanghai è stato allestito da zero dopo il mio arrivo: configurazione del robot, due postazioni di teleoperazione (Pico VR e motion capture), formazione degli operatori addetti alla raccolta dati e pipeline di addestramento. Il task è un pick-and-place (bottiglia → cestino) con un'unica istruzione fissa.

{% include svg_figure.liquid name="honor_pipeline" caption="Pipeline end-to-end su robot reale. GR00T N1.7 (3B) viene post-addestrato con il backbone visione-linguaggio congelato; l'azione a 37 dimensioni è selezionata da uno stato del robot a 115 dimensioni. Non c'è un validation set: i checkpoint sono salvati ogni 2K step e scelti tramite rollout sul robot; la loss raggiunge un plateau dopo circa 15K step." %}

{% include svg_figure.liquid name="honor_chunk" caption="Passaggio di consegne tra action chunk in inferenza. Il chunk successivo viene richiesto quando restano 15 step; le azioni diventate obsolete durante l'inferenza vengono scartate e la sovrapposizione è raccordata con un cross-fade lineare, così il robot non ha scatti tra un chunk e l'altro." %}

**Sul robot**, la fase di deposito non fallisce quasi mai: la policy tiene il passo anche quando il cestino viene trascinato rapidamente. I fallimenti di presa correlano con la posizione dell'oggetto; l'origine è nei dati (postura fissa, nessun movimento locale durante la raccolta, quindi il modello non sviluppa mai un senso della distanza) e non nella precisione del braccio. Risultato: il laboratorio ha acquisito un ciclo di iterazione interno «raccolta → fine-tuning → validazione sul robot», senza dipendere da modelli forniti dall'esterno.

## 2. Progettazione dei dati offline {#data-design}

**Perché quattro categorie di dati.** Le categorie ①–③ (standard, perturbazione in fase di presa, perturbazione in fase di deposito) insegnano alla policy a _seguire_ un oggetto o un contenitore in movimento. La categoria ④ le insegna a _recuperare_: partendo dalla posa di sospensione subito dopo una presa mancata, la dimostrazione abbassa la mano, riprende l'oggetto e lo deposita. Senza di essa, la policy spesso non si accorge che la presa è fallita: solleva una mano vuota, la porta al cestino e «deposita» il nulla. Le quattro categorie sono approssimativamente bilanciate; la robustezza mostrata nella demo qui sopra deriva da questa progettazione dei dati, non dal tuning degli iperparametri.

## 3. Infrastruttura di addestramento su robot reale con takeover umano {#infra}

### 3.1 Takeover umano e pipeline di dati guidata dagli interventi {#takeover}

<div class="ratio-16x9" style="margin-bottom: 1rem;">
  <video controls preload="metadata" poster="{{ '/assets/video/honor/takeover_demo_poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/honor/takeover_demo.mp4' | relative_url }}" type="video/mp4">
  </video>
</div>
<p class="caption">Un teleoperatore prende il controllo a metà episodio e poi lo restituisce (velocità 3×, senza audio).</p>

**Takeover umano fluido.** Apprendere su robot reale richiede che un umano possa subentrare in qualsiasi momento senza che il robot scatti. Al takeover, il topic dei comandi VLA viene reindirizzato al topic di teleoperazione e il controller emette un _incremento_ rispetto all'ultima azione VLA, anziché gli angoli di giunto assoluti del teleoperatore.

{% include svg_figure.liquid name="honor_fsm" caption="Macchina a stati di commutazione e regola di output del takeover. I takeover vengono scritti anche nei dati, così ogni episodio sa quali frame provengono dall'umano." %}

**Pipeline di dati guidata dagli interventi.** Ogni episodio viene salvato in modo persistente e l'operatore può solo correggere al ribasso il classificatore di successo, mai promuovere un fallimento a successo; le decisioni del classificatore e le statistiche di falsi positivi/negativi vengono registrate insieme. Il buffer è un anello numpy limitato con bucket di successo/fallimento, FIFO con soft-delete e campionamento pesato (correzione di importanza PER), e un endpoint HTTP di revisione consente di ispezionare ogni episodio prima che raggiunga l'addestramento. In un altro round, 127 dei 138 episodi raccolti sono entrati nel buffer come successi (11 completamente autonomi, 116 con dimostrazioni di takeover).

{% include svg_figure.liquid name="honor_datapipe" caption="Dal robot al learner: ogni episodio, compresi i fallimenti, viene registrato, valutato e caricato; il learner suddivide gli episodi in bucket in base all'esito. In basso: composizione di un round di dati su robot reale (142–416 frame per episodio)." %}

### 3.2 Ciclo di apprendimento distribuito su robot reale {#online-loop}

**Ho riprodotto il ciclo di rejection sampling di Hi-ORS e l'ho portato da π0 + un braccio Dobot a GR00T N1.7 + un umanoide.** Tre macchine girano contemporaneamente.

{% include svg_figure.liquid name="honor_arch" caption="Architettura Actor–Learner–Robot. L'Actor esegue la policy sul robot, solo gli episodi riusciti raggiungono il Learner e il Learner rimanda all'Actor i pesi addestrabili ogni 1.000 step." %}

{% include svg_figure.liquid name="honor_gates" caption="Controlli prima che un episodio entri nell'addestramento. Il classificatore di successo è una ResNet18 su un singolo frame della camera sinistra con testa a un logit, addestrata con BCE + pos_weight su 572 episodi (split a livello di episodio, augmentation online, etichette derivate automaticamente dai segnali del gripper; F1 a livello di frame 0,976). Scatta solo dopo 20 frame consecutivi sopra 0,8: questa isteresi è stata aggiunta dopo la prima sessione su robot reale, in cui il classificatore dichiarava il successo entro 1–2 s e i falsi positivi riempivano il buffer. Le ancore di dimostrazioni di base in ogni batch proteggono dal forgetting." %}

### 3.3 Risultati dell'SFT su robot reale: un nuovo task da ≈ 0% a oltre il 50% in ~140 episodi {#results}

Quando la policy si blocca, l'operatore subentra tramite Pico; i dati del takeover fluiscono direttamente nel Learner e la quota di takeover funge da metrica in tempo reale. La **Scena 1** sposta la bottiglia a destra, dove i dati offline sono scarsi. La **Scena 2** scambia l'intera disposizione destra–sinistra (cestino a sinistra, bottiglia a destra), esattamente l'opposto di tutti i dati offline, perciò la baseline SFT offline è ≈ 0%.

{% include svg_figure.liquid name="honor_curve" caption="Quota di step teleoperati per episodio durante l'SFT su robot reale, con i checkpoint distribuiti all'Actor. Ogni aggiornamento del checkpoint è seguito da un calo del takeover; l'aumento intorno all'episodio 86 corrisponde al passaggio alla scena 2. Nella fase di test (checkpoint 5000–7000) la quota di takeover scende al 18,8%." %}

<div style="overflow-x: auto; margin: 1em 0;">
<table>
  <thead><tr><th>Scena</th><th>Differenza rispetto ai dati offline</th><th>Episodi</th><th>SFT offline</th><th>Dopo l'SFT su robot reale</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Bottiglia a destra (scarsa nei dati offline)</td><td>20</td><td>non misurato</td><td><strong>55.0%</strong></td></tr>
    <tr><td>2</td><td>Cestino a sinistra, bottiglia a destra (disposizione speculare)</td><td>12</td><td>≈ 0%</td><td><strong>50.0%</strong></td></tr>
  </tbody>
</table>
</div>

Tasso di successo completamente autonomo. Perché un backbone congelato riesce comunque a imparare la disposizione speculare: la modalità di fallimento era _non muoversi affatto_ e non muoversi nella direzione sbagliata; la comprensione visiva era intatta, mancava solo la mappatura delle azioni.

## 4. Algoritmi di RL su robot reale {#algorithms}

### 4.1 Addestramento condizionato al vantaggio in stile RECAP {#recap}

Il rejection sampling è un caso degenere binario del vantaggio: tenere ogni successo, scartare ogni fallimento. **Ho portato su GR00T N1.7 l'etichettatura del vantaggio di π0.6 RECAP (come in RLinf)** così da usare _tutti_ i dati, con «buono vs. cattivo» come condizione in ingresso anziché come filtro: gli episodi falliti diventano campioni negativi invece di scarti.

{% include svg_figure.liquid name="honor_recap" caption="Pipeline in stile RECAP. La penalità di fallimento c_fail = 1000 supera la differenza tra il successo più lungo (1.000 frame) e il fallimento più corto (57 frame), quindi ogni fallimento si colloca sotto ogni successo. n = 20 step corrisponde all'orizzonte di 1 s del paper a 20 Hz. I negativi modellano solo il ramo CFG non condizionato." %}

{% include svg_figure.liquid name="honor_value_net" caption="Rete del valore. Il backbone GR00T resta congelato e non riceve gradienti; i token di immagine e di testo sono mediati (mean-pooling) separatamente perché i primi superano di gran lunga i secondi e una singola media diluirebbe il condizionamento linguistico. RLinf aggiunge un token CLS apprendibile e usa una singola testa lineare; il backbone GR00T non accetta embedding di input aggiuntivi, quindi facciamo pooling e aggiungiamo un hidden layer. Lo schizzo della distribuzione di atomi è illustrativo." %}

Finché V non è pronto, come ripiego si usano etichette basate su regole: tutti i frame di successo positivi, i frame autonomi dei fallimenti negativi e i 20 frame precedenti a ogni takeover sovrascritti come negativi. La rete del valore è addestrata separatamente e accettata solo se la Spearman ρ sugli episodi held-out (un episodio ogni 10) supera 0,55: il dry run ha raggiunto ρ = 0,647 (plateau 0,59) con loss 4,52 → 0,76, mentre un controllo con etichette rimescolate è rimasto a una ρ assoluta ≤ 0,26 e non ha soddisfatto il criterio, quindi il criterio è significativo. La concordanza tra etichette basate su V e basate su regole era appena 0,31, perciò la rete del valore resta il collo di bottiglia, e il confronto A/B su robot reale non è stato completato.

### 4.2 RAPID: adattamento rapido nello spazio del rumore {#rapid}

**RAPID** (_Rapid Adaptation from Physical Interventions via Diffusion-noise_), nello spirito di DSRL: addestrare un nuovo checkpoint richiede tempo, e finché non è pronto il robot non sa ancora eseguire il task. RAPID lascia congelati i pesi del VLA e sostituisce soltanto il rumore iniziale del flow matching, così una correzione appena fatta dall'umano può essere riutilizzata la volta successiva in cui compare uno stato simile. È stato integrato nell'inferenza on-robot a fine agosto.

{% include svg_figure.liquid name="honor_rapid" caption="RAPID. Offline, le correzioni umane vengono invertite attraverso la policy congelata fino al rumore iniziale che le riproduce (64 passi fini; l'Euler a 4 passi è troppo grossolano) e salvate in una memoria indicizzata per osservazione. In deployment, il rumore recuperato viene interpolato sfericamente con rumore gaussiano prima del normale campionamento di flow matching." %}

{% include svg_figure.liquid name="honor_dsbc_net" caption="Rete del rumore DSBC. Un piccolo MLP mappa direttamente la chiave di recupero sul rumore iniziale, sostituendo la ricerca del vicino più prossimo; il VLA resta congelato. H è l'orizzonte di azione di 40 step della action head di GR00T (30 step vengono eseguiti per inferenza); D è la sua dimensione d'azione." %}

{% include svg_figure.liquid name="honor_rapid_chart" caption="Validazione offline su 24 episodi di takeover di un task di conteggio. DSBC è in testa per ogni K (54,9–57,0); il recupero dalla memoria raggiunge solo 20 per K = 1–2 e 45–49 per K ≥ 4; il partial noising resta piatto a 37; memory_delta è sotto 8. La metrica è il guadagno DTW, non il tasso di successo su robot reale." %}

L'audit è stato **pre-registrato**: audit PASS; reversal CONDITIONAL (errore di ricostruzione 0,232, entro 0,10–0,30); spread declassato a fragile dopo una nuova esecuzione; transfer PASS (p ≈ 1e-21). Con questi criteri l'affermazione «il recupero vince per K < 10» è stata **scartata**: il disegno sperimentale ha respinto la mia stessa ipotesi. Il sistema è quindi convergente su DSBC come percorso principale, con il recupero dalla memoria come front end opzionale. I passi successivi erano distillare DSBC nella policy, ritirare gradualmente le voci di memoria e collegarlo al RL su robot reale.

### 4.3 Estensione alla loco-manipolazione {#loco}

<div class="ratio-16x9" style="margin-bottom: 1rem;">
  <video controls preload="metadata" poster="{{ '/assets/video/honor/locomanip_demo_poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/honor/locomanip_demo.mp4' | relative_url }}" type="video/mp4">
  </video>
</div>
<p class="caption">L'umanoide cammina autonomamente fino a un bancone e afferra una bottiglia: 7 clip su robot reale, velocità 5×, senza audio; i segni gialli sul pavimento sono riferimenti per il percorso di camminata.</p>

L'intero stack (takeover, ciclo di apprendimento su robot reale, RECAP e RAPID) è passato dal pick-and-place su tavolo a un task con camminata senza essere riscritto.

<div style="overflow-x: auto; margin: 1em 0;">
<table>
  <thead><tr><th>Dati di loco-manipolazione</th><th>Valore</th></tr></thead>
  <tbody>
    <tr><td>Episodi di camminata raccolti</td><td>507 episodi · 181K frame</td></tr>
    <tr><td>Conservati dopo 6 criteri di selezione</td><td>326 episodi</td></tr>
    <tr><td>Training set unito</td><td><strong>848 episodi · 306K frame (+71%)</strong></td></tr>
    <tr><td>Lunghezza mediana del percorso per episodio</td><td>0.32 m → <strong>3.2 m</strong></td></tr>
  </tbody>
</table>
</div>

**Sulle metriche, con onestà:** la fase di SFT su robot reale ha numeri completi (55% / 50%). Dopo il passaggio al task di locomozione, tutti i componenti sono stati implementati e integrati, ma su di esso non è stato ottenuto alcun miglioramento a livello di metriche: la maturità dello stack hardware e di locomozione whole-body all'epoca non consentiva una valutazione sistematica su robot reale.

## 5. Segnale di ricompensa e riaddestramento offline {#reward}

L'RL su robot reale ha bisogno di un giudice per ogni episodio e di un modo per provare l'algoritmo successivo senza impegnare il robot. Ho costruito entrambi.

### 5.1 Il classificatore di successo come ricompensa {#reward-classifier}

Ogni ricompensa del ciclo descritto sopra viene da un classificatore a singolo frame che ho addestrato: la bottiglia è nel cestino oppure no. Le etichette sono ricavate automaticamente dal segnale della pinza, quindi i 572 episodi non hanno richiesto annotazione manuale. Su 52 episodi tenuti da parte segnala il successo circa 1,5 frame dopo l'evento, e il rilevamento non è peggiorato con nove tipi di perturbazione dell'immagine.

<figure class="fig">
  <img src="{{ '/assets/img/honor_reward_stages.jpg' | relative_url }}" alt="Tre fasi del compito: prima della presa, la bottiglia spostata da una persona, la mano sopra il cestino" loading="lazy" width="1464" height="440">
  <figcaption>Che cosa deve distinguere il classificatore: prima della presa, la bottiglia spostata a metà episodio, il rilascio sopra il cestino. Vista esterna a scopo illustrativo; il classificatore vede la telecamera sulla testa del robot.</figcaption>
</figure>

<div style="overflow-x: auto; margin: 1em 0;">
<table>
  <thead><tr><th>52 episodi tenuti da parte</th><th>Risultato</th></tr></thead>
  <tbody>
    <tr><td>Accuratezza per frame / F1</td><td><strong>98,7% / 0,976</strong></td></tr>
    <tr><td>Successi rilevati</td><td>47 / 49</td></tr>
    <tr><td>Fallimenti e distrattori respinti</td><td>3 / 3</td></tr>
  </tbody>
</table>
</div>

La prima sessione su robot reale ha poi rivelato falsi positivi che nessun punteggio offline aveva mostrato: da qui l'isteresi di 20 frame (§3.2) e la verifica della sezione 6.

### 5.2 Riaddestrare dai dati registrati del robot {#offline-retraining}

Ogni episodio viene salvato, quindi un ciclo di addestramento può essere ripetuto senza il robot. La pipeline offline invia gli episodi registrati attraverso lo stesso canale di upload usato dal robot reale e lascia invariato il nucleo del Learner: addestramento online e offline condividono lo stesso codice.

La verifica ha usato 38 episodi archiviati (24 successi, 14 fallimenti; 28.625 frame). La loro suddivisione coincideva frame per frame con i log e, dopo 2.000 step di addestramento, il checkpoint esportato coincideva bit per bit con i parametri addestrati. Questo convalida la pipeline, non un miglioramento della policy: per quel checkpoint non esiste un tasso di successo su robot reale. Il vantaggio è un ciclo completo di esperimenti su algoritmo, campionamento o mix di dati senza tempo robot né operatori.

## 6. Debugging su robot reale {#debugging}

Nessuno di questi problemi poteva essere trovato rivedendo il codice offline: sono emersi solo durante lunghe sessioni su robot reale, e ciascuno è stato localizzato con una sonda o una metrica quantitativa.

<div style="overflow-x: auto; margin: 1em 0;">
<table>
  <thead><tr><th>Sintomo</th><th>Sonda / evidenza</th><th>Causa radice → correzione</th></tr></thead>
  <tbody>
    <tr><td>Generalizzazione in deriva dopo il fine-tuning</td><td>Loss held-out 0,0048 → 0,0222 allo step 2000 (×4,6); coseno della direzione dell'azione 0,995 → 0,979 → 0,961</td><td>Il mixer dei dati di base leggeva gli mp4 come BGR mentre la vision tower congelata si aspetta RGB: metà del budget di gradiente apprendeva rumore; corretto cambiando un default. Le ancore coprivano solo 29 episodi (5,6%) → ampliare il buffer di base</td></tr>
    <tr><td>Buffer riempito di falsi successi</td><td>Episodi con «successo» scattato dopo 24 e 29 step; il learner ha addestrato su di essi per oltre 1.000 step</td><td>Latch e reset condividevano un'unica soglia di 0,5, senza isteresi → latch a p &gt; 0,8 × 20 frame, reset a p ≤ 0,3 × 3 frame. Un oggetto non riposizionato in seguito ha prodotto 2.536 step spazzatura in 11 episodi, appena oltre la soglia di addestramento di 2.500 step: audit frame per frame fin dalla prima sessione</td></tr>
    <tr><td>Comportamento diverso tra addestramento, deployment e RL</td><td>Confronto campo per campo delle osservazioni nelle tre pipeline</td><td>Tipo DDS del gripper, una camera capovolta, inizializzazione della posizione della mano, indicizzazione della posizione della testa → elenco di 9 correzioni</td></tr>
    <tr><td>Il robot ruota all'inizio dell'episodio</td><td>Rotazione casuale di 6–28° all'avvio; deriva mediana dello yaw di 31° tra chunk in movimento</td><td>Ancora di yaw obsoleta + riancoraggio completo a ogni chunk → limite di 3°/chunk con tetto di 20°; 6 esecuzioni di validazione: errore di ancoraggio 0,0°, rotazione nel primo secondo ≤ 1,6°</td></tr>
    <tr><td>Frame della camera obsoleti</td><td>47% di frame consecutivi duplicati in 77 episodi su 83; sorgente 61 Hz, decodifica 54,9 Hz, effettivi ≈ 10,6 Hz sotto carico</td><td>Aggiunta l'osservabilità della freschezza dei frame</td></tr>
    <tr><td>«Il modello non si muove»</td><td>Client del trainer bloccato nei retry</td><td>Porte di actor / learner non corrispondenti. Lezione: ogni «il modello non si muove» è prima di tutto un controllo di comunicazione o di osservazione, poi un controllo dei pesi</td></tr>
  </tbody>
</table>
</div>
