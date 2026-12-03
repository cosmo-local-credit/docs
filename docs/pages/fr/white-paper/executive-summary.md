# Résumé exécutif

**Cosmo-Local Credit est déjà en service** sur [cosmolocal.credit](https://cosmolocal.credit). [Grassroots Economics Foundation](https://grassecon.org) (GEF) développe, maintient et exploite CLC App, détient les droits d’auteur sur le logiciel CLC original et assure la gestion du réseau pour ce service accessible au public. Les Émetteurs et les Gestionnaires de Bassins conservent leurs responsabilités respectives ; les logiciels tiers conservent leurs droits et licences respectifs.

Ce document présente le service en fonctionnement et distingue les propositions d’évolutions futures. Les fonctionnalités proposées sont des conceptions futures. Les fonctionnalités dépendantes du déploiement s’appliquent uniquement lorsque les conditions indiquées sont réunies.

Le **Protocole de mise en commun des engagements (CPP)** décrit comment des Bassins d’engagements gérés de manière indépendante peuvent sélectionner des engagements utilisables auprès de leur Émetteur, publier des méthodes de taux de change et des limites, détenir un inventaire et permettre des échanges assortis de responsabilités claires. Les Émetteurs restent responsables des engagements de leurs bons. Les Gestionnaires de Bassins restent responsables des règles de leurs Bassins et des garanties qu’ils assument expressément. Ni CLC App ni GEF ne constituent un garant universel.

Le protocole v1.1.0 fournit les éléments de base des échanges directs actuels : `GiftableToken`, `SwapPool`, les registres et modules d'évaluation facultatifs, les plafonds de solde des jetons du Bassin, les frais du Bassin, des frais de protocole supplémentaires et un `SwapRouter` Solidity qui calcule uniquement des cotations. L'application CLC de production et CLC Core découvrent désormais des itinéraires sur une même chaîne à travers trois Bassins au maximum, produisent des cotations à un bloc déterminé, simulent et préparent des lots atomiques signés par le portefeuille, les relaient et regroupent les enregistrements de règlement. Les contrats n'enregistrent toujours pas l'exécution dans le monde réel, ne créent pas automatiquement de parts pour les fournisseurs de liquidité, n'effectuent pas de routage interchaînes ni de compensation par lots et ne fournissent pas de réserves, garanties ou assurances universelles.

L’ancien **Sarafu Network** a appliqué les principes de mise en commun des engagements aux monnaies communautaires, aux groupes d’épargne, aux systèmes d’entraide et aux engagements de production. Ce service a ensuite évolué vers CLC App. Cette évolution ne signifiait pas que chaque compte, portefeuille, jeton, bon, Bassin, solde, rapport, participant ou obligation historique avait été transféré.

**Aperçu historique de Sarafu Network — activité sur Celo du 5 juillet 2023 au 20 juillet 2025**

**Source :** [Tableau de bord Dune Analytics](https://dune.com/grassrootseconomics/sarafu-network)

- 26 367 utilisateurs
- 285 197 échanges entre utilisateurs
- 188 Bassins d’engagements actifs distincts
- 745 bons d’échange actifs distincts
- 320 692 USD de volume d’échanges dans les Bassins
- 899 rapports publiés ([archives des rapports historiques](https://sarafu.network/reports))

Ces chiffres sont des preuves historiques, pas des chiffres actuels d'utilisation de CLC.

Ces chiffres reprennent les libellés publiés par le tableau de bord pour une période de mesure cohérente. Les notions d’« utilisateur », d’« activité » et d’« échange », ainsi que la conversion en dollars du volume des échanges dans les Bassins, dépendent des requêtes et de la méthode d’évaluation du tableau de bord ; elles ne doivent pas être considérées comme des définitions universelles des indicateurs de CLC. Ce dépôt n’a pas recalculé ces données de façon indépendante. Toute réutilisation doit conserver les dates, le lien vers la source, les libellés et la qualification historique. Les exigences de mesure proposées dans l’[Annexe C](/fr/white-paper/appendix-c-kpi-definitions) sont plus strictes pour les rapports futurs.

La conception élargie de CLC associe le routage actuel à des propositions décrivant comment des réseaux compatibles pourraient :

1. étendre les services de routage responsables à d'autres profils de registre ou de politique et à d'autres domaines ;
2. coordonner les services de réseau responsables sans dépasser la responsabilité locale;
3. soutenir des mandats de liquidité, des garanties, des réserves ou des polices d'assurance financés séparément;
4. mesurer les swaps de bassin séparément de la présentation, de l'exécution et de la décharge des bons ; et
5. utiliser un prélèvement de réseau proposé et des frais de service adoptés séparément pour financer les services partagés.

La proposition comprend un **jeton de gouvernance CLC proposé** et un **Bassin de réseau CLC proposé**. Aucun des deux ne fait partie de l’application actuelle ni de Protocol v1.1.0.

Dans le modèle proposé, les participants à la liquidité et à la gouvernance ne pourraient intervenir qu’au moyen de programmes adoptés séparément, avec des règles publiées sur l’admissibilité, les risques, les pouvoirs de contrôle, les droits de transfert, les modalités de récupération et les frais. Un dépôt ordinaire dans un Bassin ne crée automatiquement aucun droit à des parts, à un remboursement, à un retrait, à une récompense ou à la gouvernance.

L'objectif commun est le suivant:

> Augmenter l'échange responsable et l'exécution des engagements du monde réel tout en préservant les soins, l'équité, la responsabilité locale et la résilience.

L'anti-capture et la sortie crédible restent des objectifs de conception de base. Les contrôles proposés comprennent une gouvernance à retard de temps, des seuils d'approbation multiples, une délégation transparente, des règles de conflit, un examen des incidents et un processus documenté de "fork-and-migrate". Ces contrôles réduiraient certains risques de gouvernance, mais ne pourraient pas éliminer les pertes ni garantir les résultats.
