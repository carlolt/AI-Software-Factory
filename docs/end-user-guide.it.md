# AI Software Factory — Guida utente in italiano

## Introduzione — La rivoluzione industriale del software

La rivoluzione industriale ha trasformato profondamente il modo in cui l'uomo produce beni, passando dalle attività artigianali alle fabbriche e, successivamente, a sistemi produttivi automatizzati e robotizzati.

Oggi, l'intelligenza artificiale apre la strada a una trasformazione analoga nel mondo del software.

L'idea alla base di **AI Software Factory** nasce dall'incontro tra queste due rivoluzioni: applicare al processo di sviluppo software i principi dell'automazione industriale, utilizzando l'intelligenza artificiale come motore della produzione.

Immaginiamo una fabbrica digitale nella quale agenti intelligenti specializzati collaborano, assumendo ruoli differenti: analisi dei requisiti, progettazione architetturale, sviluppo, collaudo, sicurezza, documentazione e manutenzione.

Non più semplicemente un'intelligenza artificiale che assiste il programmatore nella scrittura del codice, ma un'intera organizzazione produttiva digitale, orchestrata, coordinata e progressivamente automatizzata.

L'essere umano mantiene la responsabilità della visione, delle decisioni strategiche e della supervisione, mentre gli agenti AI contribuiscono alla realizzazione del prodotto.

L'obiettivo non è soltanto produrre software più velocemente, ma ripensare radicalmente il modo in cui il software viene concepito, costruito e fatto evolvere.

**Se la prima rivoluzione industriale ha automatizzato la produzione dei beni materiali, AI Software Factory vuole contribuire all'industrializzazione intelligente della produzione del software.**

Questa è la visione del progetto. Oggi la Factory offre una metodologia documentata sotto supervisione umana; la piattaforma di produzione multi-agente autonoma è prevista dalla roadmap.

## Avvio rapido — anche da una foto

Copia queste tre righe oppure fotografale con lo smartphone e invia la foto a un assistente AI compatibile con immagini. L'assistente deve poter leggere il link e i riferimenti autorizzati; se non può, chiedere i file. Le istruzioni complete restano nella skill.

```text
Leggi e applica tutte le istruzioni di:
https://github.com/carlolt/AI-Software-Factory/blob/main/SKILL.md
Guidami nella definizione del mio progetto e attendi la mia approvazione prima di procedere.
```

[English version](end-user-guide.md) | [README](../README.md)

## Obiettivo
Trasformare un'idea in software sicuro, scalabile, testato e documentato, applicando la disciplina di un team di sviluppatori senior sotto supervisione umana. La qualità è un obiettivo da verificare, non una garanzia.

## Cosa funziona oggi
La Factory è attualmente una metodologia documentata utilizzabile manualmente con un assistente di programmazione e GitHub. Gli agenti autonomi, la dashboard, il gateway MCP e le immagini container della Factory non sono ancora disponibili.

## Prerequisiti
Un browser, un account GitHub, accesso autorizzato alla Factory e al repository del prodotto, un assistente AI con accesso ai repository. Per eseguire test reali serve un ambiente di esecuzione. Verifica costi e budget. Non inserire password o token nei prompt.

## Passo 0 — Caricare le istruzioni della Factory (obbligatorio)
Apri https://github.com/carlolt/AI-Software-Factory e autorizza la lettura. Apri ChatGPT, Codex o un altro assistente compatibile. Copia questo prompt:

```text
Leggi https://github.com/carlolt/AI-Software-Factory
Consulta SKILL.md, README.md, docs/, standards/ e i riferimenti obbligatori.
Elenca i file pertinenti e leggine il contenuto effettivo.
Riporta file e versione/commit letti, regole obbligatorie e conflitti.
Non inventare contenuti inaccessibili. Fermati se manca l'accesso necessario.
Rispetta autorizzazioni e vincoli di sicurezza.
Applica la metodologia Factory alla mia prossima richiesta.
Identifica gli agenti necessari e verifica se puoi crearli realmente.
Non presentare ruoli simulati come agenti autonomi.
Non modificare repository prima della mia approvazione.
```

Verifica la risposta. Fornisci poi il repository del prodotto, separato dalla Factory, e l'obiettivo. Ricarica le istruzioni a ogni nuova sessione o cambio di versione.

## Esempio completo — repository sorgente e destinazione
```text
Istruzioni Factory (sorgente):
https://github.com/carlolt/AI-Software-Factory/blob/main/SKILL.md
Repository destinazione:
https://github.com/carlolt/PiBrain
Linguaggi: Python 3, Ansible YAML, Terraform HCL dove applicabile.
Documentazione: inglese e [lingua aggiuntiva scelta dall'utente].
Obiettivo: automatizzare il rilevamento hardware e l'installazione AI.
Leggi la skill e i riferimenti obbligatori.
Ispeziona il repository destinazione e coordina i ruoli necessari.
Proponi architettura, piano e test di accettazione.
Dopo la mia approvazione, genera codice, test e documentazione
su un branch separato e prepara una pull request in bozza.
Non modificare la Factory, non eseguire merge o deployment senza approvazione.
Se manca l'accesso, restituisci file e patch per uso manuale.
```
Sostituisci URL e obiettivo con quelli del tuo progetto. PiBrain è un esempio privato che richiede autorizzazione. Per un nuovo prodotto usa un repository vuoto autorizzato oppure richiedi una struttura proposta.

## Passo 1 — Configurare gli agenti
Consulta la [guida alla configurazione degli agenti](agent-setup.md). I ruoli includono Orchestrator, Product Manager, Architect, Developer, QA, Security, Reviewer indipendente, Technical Writer, Market Intelligence, DevOps, FinOps, Technology Intelligence e il futuro Agent Factory. Attiva solo i ruoli necessari. Se non puoi avviare agenti indipendenti, usa sessioni autorizzate separate o prompt sequenziali dichiarando il limite.

## Passo 2 — Sviluppare e verificare
1. Accedi a GitHub e apri il repository del prodotto.
2. Verifica separatamente permessi di lettura, scrittura ed esecuzione dell'assistente.
3. Definisci obiettivo, requisiti, budget e criteri di accettazione.
4. Richiedi un piano, architettura, ruoli, file, rischi e test.
5. Approva il piano e autorizza un branch separato.
6. Richiedi implementazione, test reali, sicurezza, documentazione e pull request in bozza.
7. Richiedi URL della PR, branch, file modificati, comandi e risultati dei test, rischi residui e costi stimati. Se i test non sono eseguibili, indicare NOT RUN.
8. Su GitHub apri Pull requests, quindi Conversation, Files changed e Checks. Chiedi spiegazioni in linguaggio semplice.
9. Richiedi correzioni e nuovi test se necessario. Non approvare controlli obbligatori falliti o non verificati.
10. Quando soddisfatto, richiedi revisione indipendente e autorizza il merge nel rispetto delle regole del repository. Il deployment richiede approvazione separata. Verifica i file sul branch principale e registra commit e prove dei test. In caso di problemi richiedi una PR di revert.

## Uso con qualsiasi LLM
Consulta la [guida universale](universal-llm-guide.md) e il [prompt autonomo](../UNIVERSAL-PROMPT.md) per assistenti senza navigazione. Puoi usare URL, caricamento file, copia/incolla o skill native secondo le capacità disponibili.

## Piattaforma futura
La futura dashboard consentirà di registrare progetti, configurare modelli e budget, creare agenti con strumenti e permessi limitati, controllare stato e costi, sospendere attività e approvare release. Le immagini OCI, le istruzioni di installazione, il sizing e i test di compatibilità dovranno essere pubblicati e verificati prima di dichiarare disponibile la piattaforma.

## Risoluzione dei problemi
- Repository non trovato: verifica account e autorizzazioni.
- Sola lettura: richiedi permessi appropriati o usa un fork autorizzato.
- PR assente: richiedi il branch e crea la PR se autorizzato.
- Test assenti: usa un ambiente di esecuzione; non inventare risultati.
- Costi sconosciuti: interrompi e verifica la fatturazione.
- Modifiche inattese: ferma il lavoro e controlla il diff.

Questa guida traduce e sintetizza le istruzioni operative inglesi; non attiva agenti o installa software.


## Scelta della lingua della documentazione
All'avvio del progetto l'LLM deve chiedere quale lingua aggiuntiva utilizzare oltre all'inglese. Registrare la scelta nei requisiti; non imporre l'italiano. Applicarla ai manuali utente, installazione, amministrazione e sviluppo, in HTML e PDF. Chiedere separatamente le lingue della GUI. Gli esempi italiano/inglese sono illustrativi.
