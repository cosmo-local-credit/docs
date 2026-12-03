# Résumé exécutif

**Cosmo-Local Creditest en live**at  à    à l'heure  de[cosmolocal.credit cosmolocale.crédit](https://cosmolocal.credit). [Grassroots Economics Foundation](https://grassecon.org) (GEF) construit, entretient et exploite le .CLC App, détient les droits d'auteur sur le logiciel original de CLC et assure la gérance du service public au niveau du réseau.Gestionnaires de BassinsLes logiciels tiers conservent leurs droits et licences respectifs.  les logiciels de tierces parties conservent leur propre responsabilité.

Les fonctionnalités proposées sont des conceptions futures. Les capacités dépendantes du déploiement ne s’appliquent que lorsque les conditions énoncées sont remplies.

Le **Protocole de mise en commun des engagements (CPP)** décrit comment Bassins d’engagements, géré de manière indépendante, peut organiser des engagements remboursables, publier des méthodes et des limites de taux de change, tenir un inventaire et permettre un échange responsable. Les émetteurs restent responsables de leurs engagements en matière de bons. Gestionnaires de Bassins reste responsable des règles du bassin et de toute garantie qu'il assume expressément. Ni le CLC App ni le GEF ne sont un garant universel.

Le protocole v1.1.0 fournit les éléments de base des échanges directs actuels : `GiftableToken`, `SwapPool`, les registres et modules d'évaluation facultatifs, les plafonds de solde des jetons du Bassin, les frais du Bassin, des frais de protocole supplémentaires et un `SwapRouter` Solidity qui calcule uniquement des cotations. L'application CLC de production et CLC Core découvrent désormais des itinéraires sur une même chaîne à travers trois Bassins au maximum, produisent des cotations à un bloc déterminé, simulent et préparent des lots atomiques signés par le portefeuille, les relaient et regroupent les enregistrements de règlement. Les contrats n'enregistrent toujours pas l'exécution dans le monde réel, ne créent pas automatiquement de parts pour les fournisseurs de liquidité, n'effectuent pas de routage interchaînes ni de compensation par lots et ne fournissent pas de réserves, garanties ou assurances universelles.

L'historique **Sarafu Network** ont utilisé des concepts de regroupement d'engagements entre les monnaies communautaires, les groupes d'épargne, les systèmes d'aide mutuelle et les engagements de production. Son service est ensuite passé au CLC App. Ce n'était pas une représentation que chaque compte historique, portefeuille, jeton, bon d’échange, bassin, solde, rapport, participant ou obligation a migré.

**Historique Sarafu Network instantané  Activité Celo du 5 juillet 2023 au 20 juillet 2025**

**Nom de l'entreprise:** [Panneau d'analyse de Dune](https://dune.com/grassrootseconomics/sarafu-network)

- 26 367 utilisateurs
- 285 197 échanges entre pairs
- 188 activité unique Bassins d’engagements
- 745 bons d’échange actifs uniques
- $320,692 Volume des échanges dans le bassin
- 899 rapports publiés ([archives des rapports historiques](https://sarafu.network/reports))

Ces chiffres sont des preuves historiques, pas des chiffres actuels d'utilisation de CLC.

Ces chiffres reprennent les libellés publiés par le tableau de bord pour une période de mesure cohérente. Les notions d’« utilisateur », d’« activité » et d’« échange », ainsi que la conversion en dollars du volume des échanges dans les Bassins, dépendent des requêtes et de la méthode d’évaluation du tableau de bord ; elles ne doivent pas être considérées comme des définitions universelles des indicateurs de CLC. Ce dépôt n’a pas recalculé ces données de façon indépendante. Toute réutilisation doit conserver les dates, le lien vers la source, les libellés et la qualification historique. Les exigences de mesure proposées dans l’[Annexe C](/fr/white-paper/appendix-c-kpi-definitions) sont plus strictes pour les rapports futurs.

La conception plus large du CLC combine le routage actuel avec des propositions sur la manière dont les réseaux compatibles pourraient:

1. étendre les services de routage responsables à d'autres profils de registre ou de politique et à d'autres domaines ;
2. coordonner les services de réseau responsables sans dépasser la responsabilité locale;
3. soutenir des mandats de liquidité, des garanties, des réserves ou des polices d'assurance financés séparément;
4. mesurer les swaps de bassin séparément de la présentation, de l'exécution et de la décharge des bons ; et
5. utiliser un prélèvement de réseau proposé et des frais de service adoptés séparément pour financer les services partagés.

La proposition prévoit un **le jeton de gouvernance CLC proposé ** et une ** Réservoir de réseau CLC proposé** Il ne fait pas partie de l'application actuelle ou de Protocol v1.1.0.

Dans le cadre du modèle proposé, les participants à la liquidité et à la gouvernance ne pourraient agir que par le biais de programmes adoptés séparément avec l'éligibilité, les risques, les contrôles, les droits de transfert, les conditions de recouvrement et les règles relatives aux frais publiés. Les dépôts ordinaires ne créent aucun droit automatique de participation, de remboursement, de retrait, de récompense ou de gouvernance.

L'objectif commun est le suivant:

> Augmenter l'échange responsable et l'exécution des engagements du monde réel tout en préservant les soins, l'équité, la responsabilité locale et la résilience.

L'anti-capture et la sortie crédible restent des objectifs de conception de base. Les contrôles proposés comprennent une gouvernance à retard de temps, des seuils d'approbation multiples, une délégation transparente, des règles de conflit, un examen des incidents et un processus documenté de "fork-and-migrate". Ces contrôles réduiraient certains risques de gouvernance, mais ne pourraient pas éliminer les pertes ni garantir les résultats.
