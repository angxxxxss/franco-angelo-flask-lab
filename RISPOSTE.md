# Risposte — Laboratorio 04.04

## 1. Flask e i pacchetti

Flask è un microframework perché fornisce un nucleo piccolo per gestire richieste, route e risposte, senza imporre un ORM o un'intera struttura applicativa. In questo laboratorio `flask` realizza il server HTTP e le risposte JSON; `flask-cors` aggiunge gli header necessari alle richieste da origini diverse; `pandas` legge il CSV e lo trasforma in dati tabellari. Nel frontend Bootstrap fornisce gli stili, mentre Angular gestisce componenti, routing e HttpClient.

## 2. Dalla GET al profilo visualizzato

Il componente chiama `getProfilo()`, che restituisce un Observable di HttpClient. La sottoscrizione con `subscribe()` avvia la richiesta GET all'indirizzo configurato nell'environment. Flask trova `/api/profilo`, esegue la funzione e serializza il dizionario con `jsonify`. Flask-CORS aggiunge gli header CORS. Il browser controlla se l'origine della pagina può leggere la risposta: se il controllo riesce, HttpClient interpreta il JSON e lo passa al callback `next`. Il componente chiama `profilo.set(dati)`. Il template legge `profilo()`, quindi Angular viene avvisato e aggiorna la card. Se la richiesta fallisce viene eseguito `error` e cambia il signal dell'errore.

Per una GET semplice il browser può inviare subito la richiesta e controllare gli header della risposta. Una POST JSON, come quella per la media, richiede normalmente prima una richiesta OPTIONS di preflight.

## 3. Proprietà semplici, Ricarica e signal

Nel contesto zoneless del laboratorio, assegnare un valore a una proprietà semplice dentro una callback HTTP non notifica automaticamente Angular. La console può mostrare i dati ricevuti mentre il template conserva la visualizzazione precedente. Il clic su Ricarica è un evento gestito nel template: notifica Angular e fa comparire il valore già arrivato dalla richiesta precedente. Un signal letto nel template registra invece una dipendenza reattiva: `set()` notifica Angular quando cambia e permette di aggiornare la vista subito. Non è una regola universale di qualsiasi vecchia applicazione Angular: dipende anche dalla configurazione del rilevamento dei cambiamenti. Questo progetto abilita esplicitamente il funzionamento zoneless.

## 4. Errore CORS con risposta 200

Il 200 nel terminale indica che Flask ha elaborato correttamente la GET. Senza gli header CORS necessari, il browser impedisce al codice Angular di leggere quella risposta. Per questo il server vede un successo mentre HttpClient segnala un errore con stato 0. La restrizione CORS è applicata dal browser, non da curl: curl può leggere la stessa risposta anche senza gli header. CORS non è un sistema di autenticazione.

## 5. Porte in Codespaces

La porta 5000 deve essere pubblica nel collegamento diretto previsto dal laboratorio, così il browser può leggere l'API senza incontrare il blocco di autenticazione del port forwarding. La richiesta HttpClient parte da un'origine diversa, quella della porta 4200. La 4200 può restare privata perché l'utente autenticato apre direttamente quella pagina nel browser. Pubblicare la porta e abilitare CORS risolvono due controlli diversi: servono entrambi in questa configurazione.

## 6. File di environment

Tenere l'indirizzo API nell'environment evita di ripeterlo nei servizi e consente di cambiarlo per sviluppo e build. In questo progetto i due file scelgono automaticamente fra localhost e l'host inoltrato del Codespace. L'URL di un'API pubblica non è una password e può essere pubblicato. Il confronto con il laboratorio 04.02 riguarda eventuali chiavi o credenziali contenute nella configurazione: quelle non vanno pubblicate. Inoltre un file environment incluso nel bundle frontend è leggibile dagli utenti, quindi non deve contenere segreti nemmeno se escluso da Git.

## 7. `orient="records"`

`df.to_dict(orient="records")` produce una lista di dizionari: ogni dizionario rappresenta una riga e ha come chiavi i nomi delle colonne. Per esempio `[{"citta": "Roma", "regione": "Lazio", "popolazione": 2748000}, ...]`. Dopo `jsonify` Angular riceve un array di oggetti compatibile con `Citta[]`, facile da percorrere con `@for`. Nel codice le celle mancanti sono sostituite prima della serializzazione per evitare NaN nel JSON.

## 8. Il filtro come computed

`cittaFiltrate` è un valore derivato da `citta()` e `filtro()`. Un `computed` registra queste dipendenze, si aggiorna quando cambiano e conserva il risultato finché restano uguali. Non modifica l'array originale: cancellando il filtro ricompaiono tutte le città. Se il filtro eliminasse righe direttamente dal signal `citta`, si perderebbero i dati necessari per i filtri successivi e servirebbe ricaricarli dal server.

## 9. Dipendenze e ricostruzione dell'ambiente

`backend/requirements.txt` contiene:

```text
flask
flask-cors
pandas
```

Dopo il clone, dalla radice del repository:

```bash
python -m venv backend/.venv
source backend/.venv/bin/activate
python -m pip install -r backend/requirements.txt
python backend/app.py
```

In PowerShell il comando di attivazione è `backend\.venv\Scripts\Activate.ps1`. L'ambiente virtuale viene ricreato localmente e non è versionato. Per il frontend: `cd frontend`, `npm ci`, `npm start` in un secondo terminale.

## Prova tu — Livello 2

La pagina Media invia una POST con l'array dei voti. Flask controlla che il corpo sia un oggetto JSON, che `voti` sia una lista non vuota e che contenga soltanto numeri finiti, escludendo anche i booleani. Restituisce la media arrotondata a due decimali e il numero di elementi; negli altri casi risponde 400 con `errore`. Angular mostra `err.error.errore`. Risultato, caricamento ed errore sono signal perché cambiano dopo una risposta asincrona e devono aggiornare la pagina.
