# Angelo Franco — Flask + Angular

Laboratorio 04.04: API Flask, frontend Angular standalone e zoneless, CORS, signal e tabella delle città da CSV. Include la prova di livello 2, **Media dei voti**, e le nove risposte in [RISPOSTE.md](RISPOSTE.md).

## Avvio in Codespaces

Apri **Code → Codespaces → Create codespace on main**. Il devcontainer installa Python 3.12, Node.js 24 e le dipendenze del progetto. Attendi il completamento della configurazione.

Nel primo terminale, dalla radice:

```bash
cd backend
source .venv/bin/activate
python app.py
```

Nel secondo terminale, dalla radice:

```bash
cd frontend
npm start -- --host 0.0.0.0
```

Nella scheda **PORTS**, imposta **5000 → Port Visibility → Public**, poi apri la porta **4200** con **Open in Browser**. La 4200 può restare privata. Questa impostazione richiede un Codespace attivo: non viene configurata dal solo caricamento dei file su GitHub.

Entrambi i file `src/environments/environment*.ts` ricavano l'API dall'host del browser: `https://<nome>-4200.app.github.dev` diventa `https://<nome>-5000.app.github.dev/api`. In locale usano `http://localhost:5000/api`. Per un host diverso modifica `apiUrl` in entrambi i file. Il frontend fa richieste dirette al backend e quindi usa davvero CORS.

## Avvio sul PC

Servono Python 3.12 e Node.js 24. Dopo il clone:

```bash
git clone https://github.com/angxxxxss/franco-angelo-flask-lab.git
cd franco-angelo-flask-lab
python -m venv backend/.venv
source backend/.venv/bin/activate
python -m pip install -r backend/requirements.txt
python backend/app.py
```

In PowerShell attiva l'ambiente con `backend\.venv\Scripts\Activate.ps1`.

In un altro terminale:

```bash
cd franco-angelo-flask-lab/frontend
npm ci
npm start
```

Apri `http://localhost:4200`. Flask ascolta sulla porta 5000.

## Funzioni e prove

- **Profilo:** dati di Angelo Franco, aggiornamento con signal, pulsante Ricarica, errori visibili e saluto personalizzato. Prova “Maria Rossi”: compare “Ciao, Maria Rossi!”.
- **Città:** dieci righe lette con pandas, `@for`, `@empty` e filtro derivato con `computed`. Cerca “sic”: restano Palermo e Catania, con “2 città su 10”. Un testo inesistente mostra lo stato vuoto.
- **Media — Prova tu livello 2:** inserisci `7, 8, 6.5`; il backend restituisce media `7.17` e quantità `3`. Campo vuoto, elementi vuoti, testo e valori non finiti producono un errore 400 mostrato dalla pagina. La virgola separa i voti; il punto separa i decimali.
- Per verificare gli errori di collegamento, ferma Flask e premi Ricarica nel profilo.

| Metodo | Endpoint | Risposta |
| --- | --- | --- |
| GET | `/api/profilo` | nome, ruolo, linguaggi |
| GET | `/api/saluto/<nome>` | messaggio di saluto |
| GET | `/api/dati` | array delle dieci città |
| POST | `/api/media` | media arrotondata e numero di voti, oppure errore 400 |

```bash
curl -i http://localhost:5000/api/profilo
curl -i http://localhost:5000/api/saluto/Maria%20Rossi
curl http://localhost:5000/api/dati
curl -i http://localhost:5000/api/inesistente
curl -i -H 'Content-Type: application/json' -d '{"voti":[7,8,6.5]}' http://localhost:5000/api/media
curl -i -H 'Content-Type: application/json' -d '{"voti":[]}' http://localhost:5000/api/media
```

## Verifiche automatiche

```bash
cd backend
.venv/bin/python -m unittest discover -s tests -v
cd ../frontend
npm run build
```

I test backend verificano profilo, saluto, 404, CORS/preflight, CSV e validazione della media. `npm run build` verifica TypeScript e i template Angular. Le prove del browser descritte sopra verificano il comportamento completo.

## Note sul laboratorio

I servizi usano `@Injectable({ providedIn: 'root' })`, il decoratore Angular corretto, al posto di `@Service()` riportato nel PDF. L'API usa solo dati dimostrativi; CORS è abilitato sulle route `/api/*`. Le cartelle `.venv`, `__pycache__`, `node_modules`, `dist` e `.angular` sono escluse da Git.

Per la consegna su Classroom usa il link a questo repository. Il caricamento su Classroom va effettuato dal proprio account.
