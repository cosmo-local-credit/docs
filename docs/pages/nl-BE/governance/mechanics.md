# Bestuurmechanismen

[Grassroots Economics Foundation](https://grassecon.org) (**GEF**) bouwt, onderhoudt en beheert de **actieve [CLC App](https://cosmolocal.credit)** en verzorgt toezicht en beheer op netwerkniveau voor deze openbare dienst. Haar operationele rol omvat gedeelde software, ondersteunende diensten, platformstandaarden, catalogusmoderatie en coördinatie.

Dat toezicht bestaat naast lokale verantwoordelijkheid: Uitgevers zijn verantwoordelijk voor hun Waardebonbeloften, en Fondsbeheerders voor hun Fondsen en gepubliceerde regels. Compatibele netwerken en onafhankelijk bestuurde Fondsen kunnen verschillende rechtsvormen, stemsystemen en verantwoordelijke organisaties gebruiken.

GEF kan minimale vermelding- of veiligheidsnormen toepassen, inhoud modereren, App-functies beperken en technische activiteiten coördineren. Tenzij GEF uitdrukkelijk een andere rol voor een bepaalde regeling aanvaardt, is zij geen Uitgever van een door een gebruiker gemaakte Waardebon, Fondsbeheerder van een door een gebruiker gemaakt Fonds, garant, verzekeraar, bewaarder, kredietgever, kredietnemer, inwisselaar of partij bij een transactie tussen gebruikers.

De [Gebruiksvoorwaarden](/nl-BE/governance/terms) regelen het gebruik van de openbare App en leggen deze verantwoordelijkheden nader uit.

**Auteursrecht op de software.** Grassroots Economics Foundation heeft het auteursrecht op de oorspronkelijke CLC-software. De broncode van de CLC App is gepubliceerd onder [AGPL-3.0](https://github.com/cosmo-local-credit/clc-app/blob/master/LICENSE). Code en materiaal van derden behouden hun eigen rechten en licenties. Softwareauteursrecht, platformbeheer en zeggenschap over een afzonderlijk Fonds zijn verschillende verantwoordelijkheden.

[Begrippen en woordenschat](/nl-BE/introduction/concepts) koppelt deze publieke rollen aan contracteigendom, proxybeheer, beheer van afhankelijkheden, catalogusmoderatie en ontvangst van kosten.

## Verantwoordelijkheid per rol

- **Uitgevers van Waardebonnen** besturen hun eigen Aanbiedingen. Zij publiceren juiste informatie over identiteit, capaciteit, voorraad, waardering, vervaldatum, aanbieding ter inwisseling, nakoming, locatie, tijd, kosten, beperkingen en herstelmogelijkheden. Zij blijven verantwoordelijk voor het nakomen van die toezeggingen.
- **Fondsbeheerders** besturen toelating, samenstelling van activa, waardering, kosten, limieten, voorraad, reserves, bijdragen, conflicten, herkomst, configuratie, pauzes, upgrades en ieder garantie- of verliesverdelingsmechanisme van hun Fondsen.
- **Register- en servicebeheerders** kunnen bepalen welke Fondsen of activa in een register verschijnen en de bedrijfsvoorschriften voor opsporing, routing, monitoring, liquiditeitsondersteuning of andere gedeelde diensten. Hun dienstverleningsbevoegdheid strekt zich niet automatisch uit tot de activa van een Fonds of de verplichtingen van een uitgevende instelling.
- **Gebruikers** bepalen of een Uitgever, Waardebon, Fonds, offerte en transactie voor hen aanvaardbaar en rechtmatig zijn. Een registervermelding of App-vermelding is geen garantie of goedkeuring.

Een persoon of organisatie kan meer dan één rol vervullen, maar zij moet elke rol en de daaruit voortvloeiende conflicten en verplichtingen openbaar maken.

## Beheer op poolniveau

Een Fondsbeheerder is verantwoordelijk voor de gepubliceerde samenstelling, waardering, beperkingen, kosten, uitwisselingsvoorwaarden, aanvaarde toezeggingen, voorraadbeleid, lokale geschillen, herstelproces en toegestane bestuurswijzigingen van dat Fonds. Technische bevoegdheden kunnen verdeeld zijn over een `SwapPool`-eigenaar, proxybeheerder, beheerders van afhankelijkheden, multisig-ondertekenaars en kostenontvangers. De publieke regels moeten deze bevoegdheden afzonderlijk benoemen in plaats van ze als één rol te behandelen.

Herstel binnen een Fonds blijft bij het bevoegde bestuur en de verantwoordelijke partijen. Een Fondsbeheerder kan binnen zijn bevoegdheid een configuratie corrigeren, een toelating opschorten, een lokaal geschil behandelen of een herstelmaatregel aannemen. De beheerder kan de openbare transactiegeschiedenis niet wissen en de afzonderlijke verplichting van een Uitgever niet stilzwijgend afboeken.

## Operaties op netwerkniveau

De CLC App en ondersteunende diensten helpen deelnemers Waardebonnen te vinden, uitwisselingen te regelen en uitkomsten te controleren. Beheerders zijn verantwoordelijk voor hun eigen diensten en het uitleggen van storingen. De definitieve [softwaredocumentatie](https://software.cosmolocal.credit/core-api/) beschrijft de ondersteunende systemen en hun beheer in het Engels.

Een beheerder kan zijn eigen dienst pauzeren of corrigeren, de geïndexeerde status vernieuwen, niet-ondersteunde paden uitsluiten, een storing toelichten en afstemmen met getroffen Fondsbeheerders. Deze operationele rol geeft geen bevoegdheid om de regels van een onafhankelijk Fonds te wijzigen, de voorraad ervan te verplaatsen, een toezegging van een Uitgever kwijt te schelden of een lokaal geschil over nakoming te beslissen.

De huidige door deelnemers gestarte routing staat ook geen automatische herbalancering van Fondsen toe. Iedere dienst voor herbalancering, netting, gedeelde liquiditeit, garanties of verzekering vereist afzonderlijke opt-inbevoegdheid, controles, verantwoordelijke partijen en gepubliceerde voorwaarden.

## Beheer op registerniveau

Een register- of catalogusbeheerder kan onjuiste vermeldingen, de integriteit van identiteit en metadata, registerrechten, publicatiestatus, servicefouten en procedures voor correctie, opschorting of beroep behandelen. Een registerrecord ondersteunt ontdekking; het is geen beoordeling van de capaciteit van de Uitgever, Fonds-garantie of bewijs van nakoming.

Het corrigeren of verwijderen van een vermelding draait geen afwikkeling op de blockchain terug, verwijdert geen saldo, verandert de onafhankelijk bestuurde configuratie van een Fonds niet en boekt geen openstaande toezegging af. Voor zulke uitkomsten zijn de bevoegdheid en het proces nodig die gelden voor het betreffende contract, Fonds, de Uitgever of wettelijke verplichting.

Regionale regels voor vermeldingen kunnen goedkeuring voor nieuwe resources en wijzigingen vereisen. Inzendingen die op beoordeling wachten of zijn afgewezen, vervangen een gepubliceerde vermelding niet automatisch; het toegewezen geografische gebied begrenst de bevoegdheid van een beheerder. Een vrijstelling van beoordeling voor een vertrouwd account of beleid voor automatische publicatie is een operationele toestemming, geen aanbeveling of garantie. De [resourcereferentie](https://software.cosmolocal.credit/core-api/resources-and-visibility) beschrijft de huidige toegangs- en beoordelingsregels.

## Routebewijs en verantwoordelijkheid

Een gerouteerde uitwisseling bewaart de grenzen tussen de Fondsen. Ieder Fonds past zijn eigen regels en bevoegdheden toe. Een gezamenlijk ontvangstbewijs voegt het Fondsbestuur niet samen en draagt de verantwoordelijkheid van een Uitgever niet over aan de routebeheerder. Gebruik de [softwarereferentie voor swaps](https://software.cosmolocal.credit/contracts/swaps) voor technische transactiegegevens.

Het ontvangstbewijs kan de routekeuze, autorisatie, transactiestatus en afwikkelingsbedragen en kosten per hop aantonen. Aanbieding ter inwisseling, nakoming, tevredenheid en afboeking in de echte wereld vereisen afzonderlijk bewijs en blijven de verantwoordelijkheid van de geïdentificeerde Uitgever en het toepasselijke proces.

## Verantwoordelijke governance-structuren

Een CLC-compatibel Fonds, register of dienst kan worden bestuurd door een stichting zonder winstoogmerk, coöperatie, gemeenschapsgroep, federatie, bedrijf, multisig, overheidsinstantie, instellingsbestuur, stemsysteem op de blockchain of een andere verantwoordelijke structuur. Welke structuur ook wordt gekozen, deelnemers moeten kunnen bepalen:

- wie bevoegd is om beslissingen te nemen en uit te voeren;
- hoe activa, Uitgevers en deelnemers worden toegelaten, beoordeeld, opgeschort of verwijderd;
- hoe waarderingen, kosten, limieten, reserves, garanties en andere belangrijke instellingen worden vastgesteld en gewijzigd;
- welke afhankelijkheden of contracten kunnen worden geüpgraded, vervangen, gepauzeerd of permanent verzegeld;
- hoe belangenconflicten worden bekendgemaakt en behandeld;
- welke registraties, kennisgevingen, goedkeuringen en herzieningstermijnen van toepassing zijn;
- welke noodbevoegdheden bestaan en hoe het gebruik ervan wordt beoordeeld; en
- hoe deelnemers kunnen klagen, vertrekken, migreren of onopgeloste verplichtingen aanpakken.

De gepubliceerde regels moeten overeenstemmen met de bevoegdheden in de betreffende contracten en diensten. Het bestuur moet belangrijke beslissingen transparant en controleerbaar houden. Het mag omzetbaarheid, liquiditeit, rendement, verzekeringen, reserves of garanties niet ruimer beschrijven dan de verantwoordelijke partij daadwerkelijk kan bieden.

## Opties voor technisch bestuur

Wanneer stemmen met tokens passend is, kan een implementatie gebruikmaken van contracten van [OpenZeppelin Governor](https://docs.openzeppelin.com/contracts/4.x/api/governance) en een interface zoals Tally. Andere implementaties kunnen werken met multisig-goedkeuringen, coöperatieve besluiten, bestuursbesluiten, mandaten van publieke instanties of hybride processen.

Deze instrumenten zijn optioneel. De openbare App biedt momenteel via CLC Core routing op dezelfde blockchain die door deelnemers wordt gestart. Dat betekent niet dat er stemmen met tokens, automatische herbalancering, netting, gedeelde verzekering, liquiditeitsprogramma's op netwerkniveau of centraal bestuur door GEF bestaan. Iedere implementatie moet haar werkelijke besluitvormers, contracten, dienstverleners en beleid benoemen.

## Interface-actie en staat op de keten

Een beheerder van een App of register kan een item in een interface verbergen, markeren, opschorten of verwijderen. Die handeling pauzeert niet noodzakelijk een smart contract, draait geen voltooide transactie terug, verwijdert geen openbaar blockchainrecord of saldo en boekt geen verplichting tussen gebruikers af. Bestuursplannen moeten onderscheid maken tussen interfacebediening, bevoegdheden op de blockchain en juridische plichten die buiten de blockchain blijven bestaan.

Voor het bredere ontwerp, zie het hoofdstuk [Governance Mechanics](/nl-BE/white-paper/chapter-11-governance-mechanics) in de White Paper.

De **Kredietlimiet** van een Fonds regelt inkomende swaps van een Waardebon op basis van het werkelijke saldo plus de inkomende hoeveelheid. Een rechtstreekse bijdrage kan het saldo boven de limiet brengen; daarna kan geen extra hoeveelheid van die Waardebon via een swap binnenkomen totdat er voldoende ruimte is. De Fondsbeheerder moet onverwachte of niet-toegelaten tegoeden beoordelen zonder ontvangst als goedkeuring, aanbeveling of terugbetalingsbelofte te behandelen. Geschikte uitgaande swaps en bevoegde opnames kunnen de voorraad nog steeds verminderen.

Multisigbeheer deelt contractbevoegdheden volgens het vereiste aantal handtekeningen. Een voorstel is niet uitgevoerd alleen omdat het is ingediend of bevestigd: controleer de uitvoeringsstatus. Afzonderlijk toegestane cataloguswijzigingen en rechtstreekse bijdragen vereisen niet automatisch hetzelfde quorum. De verantwoordelijkheid van de Uitgever en die van de Fondsbeheerder staan los van het adres dat technische zeggenschap uitoefent.
