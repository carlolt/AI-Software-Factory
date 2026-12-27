# ADR-0001 — Skill modulare e caricamento progressivo

[English](0001-modular-skill.md) | [Punto di ingresso della Factory](../../SKILL.md)

- Data: 27 dicembre 2026.
- Stato: proposta nella [PR #4](https://github.com/carlolt/AI-Software-Factory/pull/4), in bozza e non integrata in main.
- Versione iniziale: [3cc3a95](https://github.com/carlolt/AI-Software-Factory/commit/3cc3a95cca88a32a5a02e71ca6ec62faa1df5d01).
- Commit della modifica: [5fdb425](https://github.com/carlolt/AI-Software-Factory/commit/5fdb4258fca4b0c807e1b6428cd2c765046f569b).

## Contesto e decisione

Il precedente SKILL.md concentrava orchestrazione, regole ingegneristiche, rilascio, documentazione ed esempi. Ogni specialista riceveva l'intero punto di ingresso anche quando solo una parte era pertinente. Manteniamo SKILL.md come punto di ingresso stabile e spostiamo le sezioni esistenti in moduli Markdown per competenza. Riutilizziamo gli standard e il verificatore della documentazione, senza aggiungere dipendenze, runtime o integrazioni specifiche di un fornitore.

Alternative valutate: prompt monolitico (semplice ma con contesto più ampio del necessario); caricatore personalizzato (prematuro per il flusso di lavoro manuale); riferimenti Markdown espliciti (scelti per portabilità e facilità di verifica). Questa è una decisione sulla struttura della documentazione: non implica che gli assistenti esterni applichino automaticamente le regole di caricamento.

## Mappa dei moduli

| Modulo | Destinatari / momento |
| --- | --- |
| [Orchestrazione](../../skill-modules/orchestration.md) | Orchestratore; ruoli, passaggi di consegne e feedback |
| [Architettura](../../skill-modules/architecture.md) | Architect, Security, QA; prima dell'approvazione del progetto |
| [Sviluppo](../../skill-modules/development.md) | Developer, Reviewer, QA; prima dell'implementazione |
| [Documentazione](../../skill-modules/documentation.md) | Technical Writer, Product Manager, QA; dalla raccolta requisiti |
| [Operazioni](../../skill-modules/operations.md) | DevOps, SecOps, SRE, Orchestratore; prima della pianificazione |
| [Esempi](../../skill-modules/examples.md) | Guida rapida facoltativa per l'operatore |

## Come si usa

1. Caricare [SKILL.md](../../SKILL.md) e gli standard obbligatori dalla medesima revisione. Registrare separatamente la revisione della Factory e il repository destinatario.
2. L'Orchestratore legge gli standard obbligatori prima della pianificazione, seleziona i ruoli e carica tutti i moduli normativi prima dell'approvazione dell'implementazione. Ogni specialista riceve il nucleo comune, il materiale del proprio ruolo e gli standard pertinenti.
3. Mantenere obbligatori Reuse Gate, approvazione umana, sicurezza, revisione indipendente e controlli di rilascio. Se manca materiale obbligatorio, lo stato è BLOCKED: non usare una versione obsoleta come sostituto.
4. Se l'assistente non supporta il caricamento selettivo, fornire insieme tutti i file applicabili. Il vecchio [Universal Prompt](../../UNIVERSAL-PROMPT.md) è uno snapshot storico da rigenerare prima del rilascio; non costituisce un'alternativa offline aggiornata.

## Risultati misurati e verifiche

| Metrica | Prima | Commit della modifica |
| --- | ---: | ---: |
| Parole nel punto di ingresso (separate da spazi) | 2.758 | 988 |
| Riduzione del punto di ingresso | — | 64,2% |
| Nuove dipendenze | — | 0 |

Il 64,2% misura la riduzione del testo del file iniziale, non dei token effettivi, dei costi API o dell'intero contesto. Per applicare tutte le regole bisogna comunque leggere i file pertinenti.

Il [verificatore della documentazione](../../scripts/check_docs.py) è stato esteso per rilevare moduli mancanti o vuoti e collegamenti obbligatori mancanti o non validi. Le verifiche della versione iniziale e della candidata sono passate in un checkout locale ricostruito. La rimozione di un modulo e la sostituzione del relativo link con un percorso inesistente sono state entrambe rilevate; dopo il ripristino il controllo è passato nuovamente. I nove file della modifica sono stati riletti da GitHub e corrispondono ai contenuti proposti. È stata verificata la conservazione delle sezioni normative; i link relativi sono stati adattati e l'esempio usa ora un repository segnaposto generico.

Per ripetere il controllo da un checkout del branch proposto:

```bash
python3 scripts/check_docs.py
```

Risultato atteso: `Required documentation and local links passed`. I test negativi vanno eseguiti soltanto in una copia temporanea.

## Controlli prima del rilascio e rollback

- NOT RUN: misurazione reale di token, costi e latenza; test comportamentali e di qualità, revisione indipendente, evidenze CI e verifica multi-provider su ChatGPT/Codex, Gemini e IBM Bob.
- Prima del merge: conciliare la PR #3 se modifica ancora file sovrapposti, rigenerare e verificare il prompt offline, eseguire i test multi-provider e ottenere approvazione umana. Nessuna modifica alle regole obbligatorie senza approvazione separata.
- Finché la PR è in bozza, per annullare la proposta basta lasciare main invariato ed eventualmente chiudere la bozza dopo approvazione. Se in futuro venisse integrata, preparare un revert revisionato del cambiamento integrato, inclusi riferimenti ai moduli, checker e avviso sul prompt offline, senza force push né sovrascrittura di attività estranee. Ripetere i controlli documentali e comportamentali.

## Fuori ambito

Questa decisione non comprende merge, deploy, rilascio, .bobignore, autenticazione effettiva dei provider o implementazione di un runtime autonomo.
