# Slimme contracten

Contracten registreren tokensaldi en voeren Fondsuitwisselingen uit. De [CLC-softwaredocumentatie](https://software.cosmolocal.credit/contracts/) is de definitieve implementatiereferentie en is momenteel beschikbaar in het Engels. Deze pagina legt uit wat deelnemers moeten begrijpen voordat ze die contracten gebruiken.

Zie [Begrippen en woordenschat](/nl-BE/introduction/concepts) voor het verschil tussen een bestuurd Commitmentfonds en het bijbehorende `SwapPool`-contract, en tussen uitwisseling en nakoming door de Uitgever.

## Waardebon (`GiftableToken`)

Een Waardebon verbindt een digitaal saldo met een gepubliceerde toezegging van een Uitgever. De voorwaarden leggen uit waarvoor de bon kan worden gebruikt, waar en wanneer hij wordt aanvaard en wie verantwoordelijk is. Het maken van een token bewijst niet dat de Uitgever de beloofde goederen of diensten kan leveren.

Lees [Waardebonnen](https://software.cosmolocal.credit/contracts/vouchers) voor de werking van het maken, uitgeven, verbranden en vervallen van tokens.

## Commitmentfonds (`SwapPool`)

Een Commitmentfonds brengt geselecteerde Waardebonnen samen onder gepubliceerde regels. Het contract houdt voorraad aan en wisselt ondersteunde activa uit. Een storting geeft de storter niet automatisch Fondsaandelen of recht op terugbetaling, opname, beloning of bestuur. Dergelijke rechten vereisen afzonderlijk bekendgemaakte voorwaarden.

De huidige actie **Storten** in de App is een rechtstreekse overboeking naar het Fondsadres. De behouden contractfunctie `deposit()` is een andere ingang met controles. De [softwaredocumentatie](https://software.cosmolocal.credit/contracts/pools#credit-limits-and-direct-contributions) vergelijkt beide met een inkomende swap.

### Samenstelling en optionele afhankelijkheden

Controleer welke Waardebonnen een Fonds aanvaardt, hoe het wisselkoersen bepaalt, welke limieten en kosten gelden en wie deze kan wijzigen. De softwarereferentie beschrijft [Fondsinstellingen en verzegeling](https://software.cosmolocal.credit/contracts/pools).

### Swapafwikkeling

Een geslaagde swap verandert de betreffende saldi. Dit bewijst niet dat een Uitgever goederen of diensten heeft geleverd. Controleer vóór bevestiging de invoer, uitvoer, ontvanger, het minimaal te ontvangen bedrag en wanneer de offerte verloopt.

Lees [Swaps offreren en afwikkelen](https://software.cosmolocal.credit/contracts/swaps) voor uitvoeringsmethoden en afwikkelingsgegevens.

### Berekening van de additieve vergoeding

Een swap kan zowel Fondskosten als aanvullende protocolkosten omvatten. Controleer het totaal in de offerte; een route door meerdere Fondsen kan bij iedere stap kosten meebrengen. De [swapreferentie](https://software.cosmolocal.credit/contracts/swaps#account-for-fees-and-settlement) houdt de berekening en het uitgewerkte voorbeeld actueel.

### Eigenaar- en upgradebevoegdheden

De Fondseigenaar kan beschikbare voorraad opnemen. Andere autoriteiten kunnen upgrades of instellingen beheren. Beoordeel deze bevoegdheden samen met de gepubliceerde regels van de Fondsbeheerder voordat je stort of op een Fonds vertrouwt. Verzegelde instellingen bewijzen op zichzelf niet dat de voorraad permanent is vergrendeld.

Zie [Fondsen](https://software.cosmolocal.credit/contracts/pools) en [Een instantie verifiëren](https://software.cosmolocal.credit/contracts/deployments#verify-an-instance) voor de technische controles.

## Waarderingsmodules

De wisselkoers van een Fonds staat los van de vermelde waarde van een Waardebon en de inwisselvoorwaarden van de Uitgever. Controleer de gekozen methode en wie de invoergegevens kan wijzigen. De softwarereferentie legt de beschikbare [Quoters](https://software.cosmolocal.credit/contracts/quoters) uit.

## Kostenbeleid en limieten

De **‘Kredietlimiet’** in de App regelt inkomende swaps van een bepaalde Waardebon in één Fonds. De controle gebruikt het daadwerkelijk aanwezige saldo plus de inkomende hoeveelheid. Dit beschrijft uitwisselingscapaciteit, geen persoonlijke lening of garantie op nakoming.

Rechtstreekse overboekingen kunnen het saldo boven die drempel brengen zonder iets via een swap terug te krijgen. **Op of boven de limiet kan geen extra hoeveelheid van die Waardebon via een swap binnenkomen.** Een uitgaande swap die aan de overige voorwaarden voldoet, kan het saldo verlagen en inkomende capaciteit herstellen. ‘Stortingslimiet’ is verouderde App-terminologie, geen algemene ontvangstbeperking voor het token. Zie [Kredietlimieten en rechtstreekse bijdragen](https://software.cosmolocal.credit/contracts/pools#credit-limits-and-direct-contributions) voor de exacte controles en de behouden stortings-API.

## Controller voor protocolkosten

Protocolkosten hebben een ingestelde ontvanger. Het ontvangen van die kosten maakt de ontvanger niet automatisch tot Fondsbeheerder of garant. Zie de [kostenreferentie](https://software.cosmolocal.credit/contracts/swaps#account-for-fees-and-settlement) voor de huidige werking en de [bestuursmechanismen](/nl-BE/governance/mechanics) voor verantwoordelijkheid en bekendmaking.
