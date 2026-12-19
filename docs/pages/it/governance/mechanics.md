# Meccanismi di governance

[Grassroots Economics Foundation](https://grassecon.org) (**GEF**) sviluppa, mantiene e gestisce la **[CLC App operativa](https://cosmolocal.credit)** e svolge un ruolo di supervisione e coordinamento della rete per questo servizio aperto al pubblico. Il suo ruolo operativo comprende software condiviso, servizi di supporto, standard della piattaforma, moderazione dei cataloghi e coordinamento.

Questa supervisione si affianca alle responsabilità locali: gli Emittenti rispondono delle promesse dei propri Buoni e i Responsabili dei Fondi dei propri Fondi e delle regole pubblicate. Le reti compatibili e i Fondi con governance indipendente possono adottare forme giuridiche, sistemi di voto e organizzazioni responsabili differenti.

GEF può applicare standard minimi di inclusione o sicurezza, moderare contenuti, limitare funzionalità dell’applicazione e coordinare le operazioni tecniche. Salvo che assuma espressamente un altro ruolo per uno specifico accordo, GEF non è l’Emittente di un Buono creato da un utente, il Responsabile di un Fondo creato da un utente, né garante, assicuratore, custode, finanziatore, debitore, soggetto che onora il buono o parte di una transazione tra utenti.

I [Termini di servizio](/it/governance/terms) disciplinano l'uso dell'App pubblica e spiegano queste responsabilità in dettaglio.

**Diritto d’autore sul software.** Grassroots Economics Foundation detiene il diritto d’autore sul software originale di CLC. Il codice sorgente di CLC App è pubblicato con licenza [AGPL-3.0](https://github.com/cosmo-local-credit/clc-app/blob/master/LICENSE). Codice e materiali di terzi mantengono i rispettivi diritti e licenze. Il diritto d’autore sul software, la gestione della piattaforma e il controllo di un singolo Fondo sono responsabilità distinte.

[Concetti e vocabolario](/it/introduction/concepts) mette in relazione questi ruoli pubblici con la proprietà dei contratti, l'amministrazione dei proxy, il controllo delle dipendenze, la moderazione del catalogo e la ricezione delle commissioni.

## Responsabilità per ruolo

- **Emittenti di buono** governano le loro offerte. Pubblicano informazioni precise sull'identità, la capacità, l'offerta, la valutazione, la scadenza, la presentazione, l'adempimento, la situazione geografica, il calendario, le tasse, le restrizioni e i rimedi e rimangono responsabili del rispetto di tali impegni.
- **Responsabili dei Fondi** regolano l'ammissione, la custodia delle attività, la valutazione, le commissioni, i limiti, l'inventario, le riserve, i contributi, i conflitti, la provenienza, la configurazione, le pause, gli aggiornamenti e qualsiasi meccanismo di garanzia o di ripartizione delle perdite per i loro fondo.
- **Gli amministratori del registro e dei servizi** possono stabilire quali pool o attività appaiono in un registro e le regole operative per la scoperta, il routing, il monitoraggio, il supporto alla liquidità o altri servizi condivisi. La loro autorità di servizio non si estende automaticamente alle attività del Fondo o agli obblighi dell'emittente.
- **Utenti** decidono se l'emittente, il buono, il fondo, l'offerta e la transazione sono accettabili e leciti per loro. L'iscrizione al registro o l'iscrizione all'app non è una garanzia o un'approvazione.

Una persona o un'organizzazione può svolgere più di un ruolo, ma deve rivelare ciascun ruolo e i conflitti e gli obblighi che ne derivano.

## Gestione a livello di Fondo

Un Responsabile del Fondo è responsabile della cura pubblicata, della valutazione, delle limitazioni, delle commissioni, delle condizioni di scambio, degli impegni accettati, della politica di inventario, delle controversie locali, del processo di riparazione e dei cambiamenti di governance autorizzati. L'autorità tecnica può essere ripartita tra un `SwapPool` proprietario, amministratore delegato, controllori di dipendenze, firmatari multisig e destinatari delle commissioni; le norme pubbliche dovrebbero identificare tali poteri piuttosto che trattarli come un unico ruolo.

La riparazione all'interno di un Fondo rimane affidata alla sua amministrazione autorizzata e alle parti responsabili. Un Steward può correggere una configurazione, sospendere un'ammissione, affrontare una controversia locale o adottare un rimedio nell'ambito della sua autorità. Non può cancellare la cronologia delle transazioni pubbliche o assolvere in silenzio all'obbligo di un emittente di fornire un Buono separato.

## Operazioni a livello di rete

La CLC App e i servizi di supporto aiutano i partecipanti a trovare Buoni, organizzare scambi e verificarne l'esito. Gli operatori sono responsabili dei propri servizi e di spiegare i malfunzionamenti. La [documentazione definitiva del software](https://software.cosmolocal.credit/core-api/) descrive i sistemi di supporto e il loro funzionamento, in inglese.

Un operatore può mettere in pausa o correggere il proprio servizio, aggiornare lo stato indicizzato, escludere i percorsi non supportati, spiegare un guasto e coordinarsi con gli Steward interessati. Tale ruolo operativo non conferisce l'autorizzazione a modificare le regole di un Fondo indipendente, spostare il suo inventario, rinunciare all'impegno di un emittente o risolvere una controversia in materia di esecuzione locale.

Anche l'attuale routing avviato dai partecipanti non autorizza il riequilibrio automatico del Fondo. Qualsiasi servizio di riequilibrio, compensazione, liquidità condivisa, garanzia o assicurazione richiederebbe autorità, controlli, parti responsabili e condizioni pubblicate separati.

## Amministrazione a livello di registro

Un amministratore di registro o catalogo può affrontare elenchi errati, l'integrità dell'identità e dei metadati, le autorizzazioni del registro, lo stato di pubblicazione, i guasti del servizio e le procedure di correzione, sospensione o ricorso. Una registrazione di registro aiuta la scoperta; essa stessa non è una valutazione della capacità dell'emittente, una garanzia del Fondo o un record di adempimento.

La rettifica o la rimozione di una quotazione non revoca un regolamento on-chain, non rimuove un saldo, non modifica la configurazione indipendentemente governata di un Fondo né assolve un impegno in essere. Tali risultati richiedono l'autorità e il processo applicabili al contratto, al Fondo, all'emittente o all'obbligo giuridico in questione.

Le regole regionali di inclusione possono richiedere l'approvazione di nuove risorse e modifiche. Le richieste in attesa o respinte non sostituiscono automaticamente una voce pubblicata; l'assegnazione geografica di un amministratore ne limita l'autorità. Un'esenzione per account attendibili o una regola di pubblicazione automatica è un permesso operativo, non un'approvazione di merito o una garanzia. La [documentazione delle risorse](https://software.cosmolocal.credit/core-api/resources-and-visibility), in inglese, descrive il funzionamento attuale di autorizzazioni e revisioni.

## Evidenza del percorso e responsabilità

Uno scambio instradato mantiene distinti i Fondi che lo compongono. Ogni Fondo applica le proprie regole e i propri controlli. Una ricevuta congiunta non unisce la governance dei Fondi né trasferisce la responsabilità di un Emittente all'operatore del percorso. Per i registri tecnici delle transazioni, consulti il [riferimento sugli scambi del software](https://software.cosmolocal.credit/contracts/swaps).

La ricevuta può dimostrare la selezione del percorso, l'autorizzazione, lo stato della transazione, gli importi di regolamento per salto e le commissioni. La presentazione nel mondo reale, l'adempimento, la soddisfazione e lo scarico richiedono prove separate e rimangono con l'emittente identificato e il processo applicabile.

## Strutture di governance responsabili

Un Fondo, un registro o un servizio compatibile con CLC può essere governato da una fondazione senza scopo di lucro, una cooperativa, un gruppo comunitario, una federazione, un'impresa, un multisig, un'agenzia pubblica, un consiglio istituzionale, un sistema di voto on-chain o un'altra struttura responsabile. Qualunque sia la struttura scelta, i partecipanti dovrebbero essere in grado di determinare:

- che è autorizzato a prendere e ad eseguire decisioni;
- il modo in cui gli asset, gli emittenti e i partecipanti vengono ammessi, esaminati, sospesi o rimossi;
- il modo in cui vengono stabilite e modificate le valutazioni, le commissioni, i limiti, le riserve, le garanzie e altre impostazioni sostanziali;
- quali dipendenze o contratti possono essere aggiornati, sostituiti, sospesi o sigillati in modo permanente;
- le modalità di divulgazione e di gestione dei conflitti di interesse;
- quali registri, notifiche, approvazioni e periodi di riesame si applicano;
- quali poteri di emergenza esistono e come viene riesaminato il loro utilizzo; e
- il modo in cui i partecipanti possono lamentarsi, uscire, migrare o affrontare obblighi irrisolti.

Le norme pubblicate dovrebbero corrispondere ai poteri disponibili nei contratti e nei servizi pertinenti. La governance dovrebbe mantenere le decisioni sostanziali trasparenti e verificabili e non dovrebbe descrivere convertibilità, liquidità, rendimenti, assicurazioni, riserve o garanzie in modo più ampio di quanto la parte responsabile possa effettivamente fornire.

## Opzioni di governance tecnica

Qualora il voto token sia appropriato, una distribuzione può utilizzare [OpenZeppelin Governatore](https://docs.openzeppelin.com/contracts/4.x/api/governance) contratti e un'interfaccia come Tally. Altre implementazioni possono basarsi su approvazioni multisig, risoluzioni di cooperazione, decisioni del consiglio di amministrazione, mandati delle agenzie pubbliche o processi ibridi.

Questi strumenti sono facoltativi. L'App pubblica attualmente fornisce il routing della stessa catena avviato dai partecipanti attraverso CLC Core, ma ciò non implica voto token, riequilibrio automatico, compensazione, assicurazione condivisa, programmi di liquidità di rete o governance centrale da parte di GEF. Ogni implementazione deve identificare i suoi attuali responsabili delle decisioni, contratti, fornitori di servizi e politiche.

## Azione dell'interfaccia e stato in catena

L'operatore di app o il gestore di registro può nascondere, segnalare, sospendere o rimuovere un elemento da un'interfaccia. Tale azione non richiede necessariamente la sospensione di un contratto intelligente, l'annullamento di una transazione completata, la rimozione di un record di blockchain pubblico, l'eliminazione di un saldo o l'adempimento di un obbligo tra gli utenti. I piani di governance dovrebbero distinguere i controlli di interfaccia dalle autorità che esistono in catena e dai doveri legali che continuano fuori della catena.

Per un approccio più ampio, vedere il Libro bianco [Capitolo Meccanica della governance](/it/white-paper/chapter-11-governance-mechanics).

Il **Limite di credito** di un Fondo regola gli scambi in ingresso di un Buono, usando il saldo reale più l'importo in ingresso. Un contributo diretto può portare il saldo oltre il limite; nessuna ulteriore quantità di quel Buono può allora entrare tramite scambio finché non torna disponibile un margine sufficiente. Il Responsabile dovrebbe valutare i saldi inattesi o non ammessi senza considerare la ricezione come approvazione, sostegno o promessa di rimborso. Gli scambi in uscita ammissibili e i prelievi autorizzati possono ancora ridurre l'inventario.

Il controllo multisig condivide l'autorità sul contratto secondo la soglia di firme configurata. Una proposta non è eseguita per il solo fatto di essere stata presentata o confermata: controlli lo stato di esecuzione. Le modifiche al catalogo autorizzate separatamente e i contributi diretti non richiedono automaticamente lo stesso quorum. Le responsabilità dell'Emittente e del Responsabile del Fondo restano distinte dall'indirizzo che esercita il controllo tecnico.
