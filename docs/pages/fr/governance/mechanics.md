# Mécanismes de gouvernance

[Grassroots Economics Foundation](https://grassecon.org) (**GEF**) développe, maintient et exploite **[CLC App](https://cosmolocal.credit), déjà en service**, et assure la supervision et la gestion du réseau pour ce service accessible au public. Son rôle opérationnel couvre les logiciels partagés, les services de soutien, les normes de la plateforme, la modération des catalogues et la coordination.

Cette supervision s’articule avec les responsabilités locales : les Émetteurs répondent des engagements de leurs bons d’échange, et les Gestionnaires de Bassins répondent de leurs Bassins et des règles publiées. Les réseaux compatibles et les Bassins gérés de manière indépendante peuvent adopter différentes formes juridiques, différents systèmes de vote et différentes organisations responsables.

GEF peut appliquer des normes minimales de référencement ou de sécurité, modérer les contenus, restreindre des fonctionnalités de l’application et coordonner les opérations techniques. Sauf si elle accepte expressément un autre rôle dans un cas précis, GEF n’est ni l’Émetteur d’un bon d’échange créé par un utilisateur, ni le Gestionnaire d’un Bassin créé par un utilisateur, ni un garant, assureur, dépositaire, prêteur, emprunteur, prestataire chargé d’honorer un bon, ou partie à une transaction entre utilisateurs.

Les [Conditions d’utilisation](/fr/governance/terms) régissent l’utilisation de l’application accessible au public et expliquent ces responsabilités en détail.

**Droits d’auteur du logiciel.** Grassroots Economics Foundation détient les droits d’auteur sur le logiciel CLC original. Le code source de CLC App est publié sous licence [AGPL-3.0](https://github.com/cosmo-local-credit/clc-app/blob/master/LICENSE). Le code et les contenus de tiers conservent leurs droits et licences respectifs. Les droits d’auteur du logiciel, l’exploitation de la plateforme et le contrôle d’un Bassin relèvent de rôles distincts.

[Concepts et vocabulaire](/fr/introduction/concepts) relie ces rôles aux pouvoirs liés à la propriété des contrats, à l’administration des proxies, au contrôle des dépendances, à la modération des catalogues et à la perception des frais.

## Responsabilité par rôle

- **Les Émetteurs de bons d’échange** gèrent leurs propres Offres. Ils publient des informations précises sur leur identité, leur capacité, l’offre disponible, l’évaluation, l’expiration, la présentation des bons, l’exécution des engagements, les lieux, les délais, les frais, les restrictions et les recours. Ils restent responsables du respect de ces engagements.
- **Les Gestionnaires de Bassins** gèrent l’admission, la sélection des actifs, l’évaluation, les frais, les limites, l’inventaire, les réserves, les contributions, les conflits, la provenance, la configuration, les suspensions, les mises à niveau et tout mécanisme de garantie ou de répartition des pertes de leurs Bassins.
- **Les gestionnaires de registres et de services** peuvent déterminer quels Bassins ou actifs figurent dans un registre et fixer les règles de fonctionnement de la découverte, du routage, du suivi, du soutien à la liquidité ou d’autres services partagés. Leurs pouvoirs sur ces services ne s’étendent pas automatiquement à l’inventaire d’un Bassin ni aux obligations d’un émetteur.
- **Utilisateurs** décider si un émetteur, un bon d’échange, un bassin, un devis et une transaction sont acceptables et légaux pour eux. Une inscription dans le registre ou une liste d'applications n'est pas une garantie ou une approbation.

Une personne ou une organisation peut occuper plus d'un rôle, mais elle doit divulguer chaque rôle et les conflits et obligations qui en découlent.

## Gouvernance au niveau du Bassin

Un Gestionnaire de Bassin répond des règles publiées de ce Bassin concernant la sélection, l’évaluation, les limites, les frais, les conditions d’échange, les engagements acceptés, la politique d’inventaire, les litiges locaux, les procédures de réparation et les changements de gouvernance autorisés. Les pouvoirs techniques peuvent être répartis entre le propriétaire du `SwapPool`, l’administrateur du proxy, les contrôleurs de dépendances, les signataires d’un multisig et les bénéficiaires des frais; les règles publiques doivent distinguer ces pouvoirs au lieu de les présenter comme un rôle unique.

Les mesures correctives au sein d’un Bassin restent du ressort de sa gouvernance autorisée et des parties responsables. Un Gestionnaire peut corriger une configuration, suspendre une admission, traiter un litige local ou adopter une mesure corrective dans les limites de son autorité. Il ne peut pas effacer l’historique public des transactions ni libérer discrètement un émetteur de l’engagement distinct associé à son bon d’échange.

## Opérations au niveau du réseau

La CLC App et ses services aident les participants à découvrir des Bons d’échange, à organiser des échanges et à en vérifier le résultat. Les opérateurs sont responsables de leurs propres services et de l’explication des défaillances. La [documentation des logiciels](https://software.cosmolocal.credit/core-api/), référence technique disponible en anglais, décrit ces systèmes et leur exploitation.

Un opérateur peut suspendre ou corriger son propre service, actualiser l’état indexé, exclure les chemins non pris en charge, expliquer une défaillance et se coordonner avec les Gestionnaires concernés. Ce rôle opérationnel ne lui donne pas le pouvoir de modifier les règles d’un Bassin indépendant, d’en déplacer l’inventaire, d’annuler l’engagement d’un émetteur ou de trancher un litige local relatif à l’exécution.

Le routage actuel lancé par les participants n’autorise pas non plus le rééquilibrage automatique des Bassins. Tout service de rééquilibrage, de compensation, de liquidité partagée, de garantie ou d’assurance exigerait une autorité, des contrôles, des parties responsables et des conditions publiées distinctes.

## Gouvernance au niveau des registres

Un gestionnaire de registre ou de catalogue peut traiter les fiches incorrectes, l’intégrité des identités et des métadonnées, les autorisations du registre, le statut de publication, les défaillances du service et les procédures de correction, de suspension ou d’appel. Une inscription au registre facilite la découverte; elle ne constitue pas une évaluation de la capacité de l’émetteur, une garantie du Bassin ni une preuve d’exécution.

La correction ou la suppression d’une fiche n’annule pas un règlement sur la chaîne, ne supprime pas un solde, ne modifie pas la configuration gouvernée indépendamment d’un Bassin et n’acquitte pas un engagement en cours. De tels effets exigent l’autorité et la procédure applicables au contrat, à l’inventaire, à l’émetteur ou à l’obligation juridique concernée.

Les règles régionales de référencement peuvent imposer une approbation pour les nouvelles ressources et leurs modifications. Les demandes en attente ou refusées ne remplacent pas automatiquement une inscription publiée ; l’affectation géographique d’un administrateur limite son autorité. Une dispense pour compte de confiance ou une règle de publication automatique est une autorisation opérationnelle, pas une approbation de fond ni une garantie. La [référence des ressources](https://software.cosmolocal.credit/core-api/resources-and-visibility), en anglais, décrit les autorisations et procédures d’examen actuelles.

## Preuves de l’itinéraire et responsabilité

Un échange routé préserve les limites entre les Bassins. Chaque Bassin applique ses propres règles et contrôles. Un reçu commun ne fusionne pas la gouvernance des Bassins et ne transfère pas la responsabilité d’un Émetteur à l’opérateur du routage. Pour les enregistrements techniques des transactions, consultez la [référence des échanges](https://software.cosmolocal.credit/contracts/swaps).

Le reçu peut prouver la sélection de l’itinéraire, l’autorisation, le statut de la transaction, les montants réglés et les frais à chaque étape. La présentation, l’exécution réelle et l’acquittement exigent des preuves distinctes et restent sous la responsabilité de l’émetteur identifié et de la procédure applicable.

## Structures de gouvernance responsables

Un bassin, un registre ou un service CLC-compatible peut être géré par une fondation à but non lucratif, une coopérative, un groupe communautaire, une fédération, une entreprise, un multisig, une agence publique, un conseil institutionnel, un système de vote en chaîne ou une autre structure responsable. Quelle que soit la structure choisie, les participants devraient pouvoir déterminer:

- qui a le pouvoir de prendre et d'exécuter des décisions;
- la manière dont les actifs, les émetteurs et les participants sont admis, réexaminés, suspendus ou retirés;
- les modalités d'établissement et de modification des évaluations, des frais, des limites, des réserves, des garanties et d'autres paramètres importants;
- les dépendances ou contrats pouvant être améliorés, remplacés, mis en pause ou scellés définitivement;
- la manière dont les conflits d'intérêts sont divulgués et traités;
- les enregistrements, les avis, les approbations et les périodes d'examen applicables;
- quels sont les pouvoirs d'urgence et comment leur utilisation est contrôlée ; et
- comment les participants peuvent se plaindre, se retirer, migrer ou s'attaquer à des obligations non résolues.

Les règles publiées devraient correspondre aux pouvoirs disponibles dans les contrats et services pertinents. La gouvernance devrait maintenir la transparence et la vérifiabilité des décisions importantes et ne devrait pas décrire la convertibilité, la liquidité, les rendements, les assurances, les réserves ou les garanties de manière plus large que ce que la partie responsable peut effectivement fournir.

## Options de gouvernance technique

Lorsque le vote symbolique est approprié, un déploiement peut utiliser [OpenZeppelin Gouverneur](https://docs.openzeppelin.com/contracts/4.x/api/governance) des contrats et une interface telle que Tally. D'autres déploiements peuvent s'appuyer sur des approbations multisig, des résolutions de coopération, des décisions du conseil d'administration, des mandats d'agences publiques ou des processus hybrides.

Ces outils sont facultatifs. L'application publique fournit actuellement un routage de même chaîne initié par les participants via CLC Core, mais cela n'implique pas le vote par jeton, le rééquilibrage automatique, la compensation, l'assurance partagée, les programmes de liquidité du réseau ou la gouvernance centrale par GEF. Chaque déploiement doit identifier ses décideurs, contrats, fournisseurs de services et politiques.

## Action de l'interface et état en chaîne

Un opérateur d'application ou un administrateur du registre peut masquer, marquer, suspendre ou supprimer un élément d'une interface. Cette action n'interrompt pas nécessairement un contrat intelligent, n'annule pas une transaction terminée, ne supprime pas un enregistrement public de la chaîne de blocs, n'élimine pas un solde ou n'exécute pas une obligation entre utilisateurs. Les plans de gouvernance devraient distinguer les contrôles d'interface des autorités qui existent dans la chaîne et des obligations légales qui persistent en dehors de la chaîne.

Pour une conception plus large, voir le livre blanc de [Chapitre mécanique de la gouvernance](/fr/white-paper/chapter-11-governance-mechanics).

La **Limite de crédit** d’un Bassin encadre les échanges entrants d’un Bon, d’après les avoirs réels augmentés du montant entrant. Une contribution directe peut faire dépasser la limite ; aucun montant supplémentaire de ce Bon ne peut alors entrer par échange tant qu’une marge suffisante ne se libère pas. Le Gestionnaire doit examiner les avoirs inattendus ou non admis sans considérer leur réception comme une approbation, un soutien ou une promesse de remboursement. Les échanges sortants admissibles et les retraits autorisés peuvent encore réduire les avoirs.

Le contrôle par multisignature partage l’autorité sur le contrat selon le seuil de signatures prévu. Une proposition n’est pas exécutée du seul fait de son dépôt ou de sa confirmation : vérifiez son état d’exécution. Les modifications du catalogue autorisées séparément et les contributions directes n’exigent pas automatiquement le même quorum. La responsabilité de l’Émetteur et celle du Gestionnaire restent distinctes de l’adresse qui exerce le contrôle technique.
