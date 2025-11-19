# agentyt

Ein  Tool zur Analyse und Zusammenfassung von YouTube-Video-Transkripten.

## Was macht das Tool?

`agentyt` holt sich die Untertitel von kurzen YouTube-Videos, analysiert sie mit spezialisierten KI-Agenten und erstellt eine strukturierte Markdown-Zusammenfassung – mit Kapiteln, wichtigen Zitaten, TL;DR, Glossar und Hauptaussagen.

Das Projekt ist bewusst simpel gehalten und eignet sich gut zum Experimentieren mit Transcript-Processing und LLM-Workflows.

## Input

- Eine YouTube-URL (wird beim Start abgefragt)  
  Beispiel: `https://www.youtube.com/watch?v=XXXXXXXXXXX`
- Das Video muss englische Untertitel haben (automatisch oder manuell)
- **Wichtig:** Maximal 2,5 Minuten Länge

## Output

Eine Markdown-Datei im Ordner `output/`, z.B. `output/my-video-title.md`

Die Datei enthält:
- **TL;DR** – Zusammenfassung in 2–3 Sätzen
- **Hauptpunkte** – 5–10 zentrale Aussagen
- **Kapitel** – Logische Abschnitte mit Zeitstempeln und Beschreibungen
- **Zitate** – 3–5 wichtige Aussagen mit exakten Zeitstempeln
- **Glossar** – Erklärungen zu Fachbegriffen

## Wofür ist das gut?

Du kannst damit schnell strukturierte Zusammenfassungen aus Kurz-Videos erstellen – praktisch für:
- Notizen & Lernmaterial
- Content-Repurposing (Blog-Posts, Social Media)
- SEO-optimierte Textversionen von Videos
- Schnelle Reviews ohne das ganze Video schauen zu müssen

## Setup (lokal)

**Voraussetzungen:**
- Python 3.10 oder höher
- OpenAI API Key (siehe `example.env`)

**Installation:**

1. Repository klonen:
   ```bash
   git clone <repo-url>
   cd agentyt
   ```

2. Virtual Environment erstellen:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # macOS/Linux
   # oder
   .venv\Scripts\activate     # Windows
   ```

3. Dependencies installieren:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. `.env`-Datei anlegen:
   ```bash
   cp example.env .env
   ```
   
   Dann in `.env` eintragen:
   ```
   OPENAI_API_KEY=sk-dein-api-key-hier
   OPENAI_CHAT_MODEL=gpt-4o-mini
   ```

5. Programm starten:
   ```bash
   python main.py
   ```

Du wirst nach einer YouTube-URL gefragt. Die fertige Markdown-Datei landet dann in `output/`.

## Einschränkungen

- **Videolänge:** Max. 2,5 Minuten (150 Sekunden) – bewusste Design-Entscheidung für schnelle Tests und niedrige API-Kosten
- **Untertitel nötig:** Videos ohne Captions können nicht verarbeitet werden
- **Sprache:** Aktuell nur englische und deutsche Transkripte unterstützt
- **Edge Cases:** Mehrsprachige Videos oder fehlerhafte Zeitstempel können zu ungenauen Ergebnissen führen

## Ideen für Erweiterungen

Falls du das Projekt weiterentwickeln willst:

- **Längere Videos:** Transcript in Chunks aufteilen und sequenziell/parallel analysieren
- **Task Queue:** Celery, RQ oder Cloud-Queues (AWS SQS) für asynchrone Verarbeitung
- **Caching:** Transcripts und LLM-Antworten cachen (Redis, SQLite) um Kosten zu sparen
- **Mehrsprachigkeit:** Andere Sprachen unterstützen (DE, FR, ES, etc.)
- **Vector DB:** Embeddings erstellen und in Pinecone/Milvus/FAISS speichern für semantische Suche
- **Web-API:** FastAPI-Endpoint bauen + simples Frontend für Upload & Viewing
- **Tests & CI:** Pytest-Tests schreiben, GitHub Actions für automatisches Testing
- **Docker:** Container-Image erstellen für einfacheres Deployment

## Projektstruktur

```
agentyt/
├── main.py              # Hauptprogramm (CLI)
├── preprocessing.py     # Video-ID, Dauer, Transcript holen
├── agent.py             # KI-Agenten für Analyse
├── output.py            # Markdown-Generierung
├── schema.py            # Pydantic-Modelle
├── config.py            # Settings & Env-Vars
├── output/              # Generierte Markdown-Dateien
├── .env                 # API-Keys (nicht committen!)
├── example.env          # Beispiel-Config
├── requirements.txt     # Python-Dependencies
└── README.md            # Diese Datei
```

## Technische Details

**Libraries:**
- `youtube-transcript-api` – Transkripte von YouTube holen
- `pytubefix` – Video-Metadaten abrufen (pytube-Fork, der noch funktioniert)
- `pydantic-ai` – KI-Agenten mit strukturiertem Output
- `openai` – LLM-Provider
- `pydantic` – Datenvalidierung

**Workflow:**
1. Video-ID aus URL extrahieren
2. Metadaten (Titel, Dauer) abrufen → Validierung (max. 2,5 Min)
3. Transkript downloaden
4. **Parallel:** 4 spezialisierte Agenten analysieren das Transkript
   - Agent 1: Kapitel extrahieren
   - Agent 2: Wichtige Zitate finden
   - Agent 3: Glossar erstellen
   - Agent 4: TL;DR & Hauptpunkte generieren
5. Markdown-Datei generieren und speichern

## Tipps

- **Kosten sparen:** Nutze `gpt-5-mini` oder `gpt-5-nano` statt `gpt-5`
- **Schnellere Verarbeitung:** Kürze die Transcript-Länge in `agent.py` (aktuell unbegerenzt)
- **Debugging:** Setze `print()`-Statements in die Agent-Funktionen, um zu sehen, was der LLM zurückgibt



---

**Hinweis:** Das ist ein Proof-of-Concept. Für Production-Use würde ich Tests, Error-Handling und Monitoring ergänzen.
```

