# Protokoll

Die Bündelung von Verpflichtungen ist bereits in der **[laufenden CLC App](https://cosmolocal.credit)** verfügbar, die [Grassroots Economics Foundation](https://grassecon.org) entwickelt und betreibt. Diese Seite erklärt das Protokoll hinter diesem Dienst.

Das **Commitment-Pooling-Protokoll (CPP)** beschreibt, wie unabhängig verwaltete Fonds Gutscheine auswählen, Tauschregeln veröffentlichen und den Tausch ermöglichen. Ein Inhaber nutzt einen Gutschein später bei dessen Herausgeber für die versprochenen Waren oder Dienstleistungen. Das sind getrennte Schritte mit getrennten Verantwortlichkeiten.

Diese Website erklärt diese Konzepte und die Nutzung der CLC App. Die [CLC-Softwaredokumentation](https://software.cosmolocal.credit/) ist die maßgebliche Referenz für Softwareimplementierung, Verträge, APIs, Bereitstellung und Betrieb. Sie ist derzeit auf Englisch verfügbar.

Die gemeinsamen Begriffe stehen unter [Konzepte und Begriffe](/de/introduction/concepts). Das [Whitepaper](/de/white-paper) beschreibt den bestehenden Dienst und unterscheidet davon gesondert gekennzeichnete Vorschläge für künftige Entwicklungen.

Zum aktuellen Kontozugang, zur Profilsichtbarkeit, zu Katalogberechtigungen und Nachrichten finden Sie englische Software-Anleitungen unter [Authentifizierung](https://software.cosmolocal.credit/core-api/authentication), [Ressourcen und Sichtbarkeit](https://software.cosmolocal.credit/core-api/resources-and-visibility) und [Nachrichten](https://software.cosmolocal.credit/core-api/messaging). Aktuelle Kreditlimits beschränken eingehende Tauschvorgänge; gewöhnliche Beiträge können den Bestand über den Schwellenwert erhöhen. Die [Fonds-Dokumentation](https://software.cosmolocal.credit/contracts/pools#credit-limits-and-direct-contributions) erklärt den Unterschied.

## Bereitstellungsmuster

Verschiedene Gemeinschaften und Organisationen können kompatible Software nach eigenen Regeln betreiben. Grassroots Economics Foundation betreibt die [öffentliche CLC App](https://cosmolocal.credit). Jede Bereitstellung sollte ihre Betreiber, Verträge und verantwortlichen Stellen nennen.

Vertragsadressen, Bereitstellungsanleitungen und die Prüfung von Eigentümern und Upgradebefugnissen finden Sie unter [Bereitstellung und Verifizierung](https://software.cosmolocal.credit/contracts/deployments). Für den Betrieb der unterstützenden Dienste beginnen Sie mit der [CLC Core API](https://software.cosmolocal.credit/core-api/).

## Komponentenübersicht

Nutzen Sie die Softwarereferenz für:

| Thema | Maßgebliche Softwaredokumentation |
| --- | --- |
| Erstellung, Umlaufmenge und Ablauf von Gutscheinen | [Gutscheine](https://software.cosmolocal.credit/contracts/vouchers) |
| Konfiguration, Einzahlungen, Abhebungen und Kontrolle von Fonds | [Fonds](https://software.cosmolocal.credit/contracts/pools) |
| Berechnung von Wechselkursen | [Kursmodule (Quoter)](https://software.cosmolocal.credit/contracts/quoters) |
| Tauschausführung, Gebühren und Transaktionsaufzeichnungen | [Tausche berechnen und abwickeln](https://software.cosmolocal.credit/contracts/swaps) |
| Tausch über mehrere Fonds | [Routing](https://software.cosmolocal.credit/contracts/routing) |
| Auffindbarkeit und unterstützende Verträge | [Register und Hilfsmittel](https://software.cosmolocal.credit/contracts/registries) |
| API-Anfragen und -Antworten | [OpenAPI-Referenz](https://software.cosmolocal.credit/core-api/reference) |
| Backend- und Routing-Einstellungen | [Konfiguration](https://software.cosmolocal.credit/core-api/configuration) |

## Tausch über Routen auf Anwendungsebene

Die App kann Teilnehmenden beim Tausch über mehrere Fonds helfen, wenn eine geeignete Route verfügbar ist. Die teilnehmende Person prüft das Kursangebot und autorisiert den Tausch. Jeder Fonds behält seine eigenen Regeln und verantwortlichen Parteien.

Unter [Routen und Verantwortlichkeiten](/de/protocol/network) erfahren Sie, was das für Teilnehmende bedeutet. Die [Routing-Implementierung](https://software.cosmolocal.credit/contracts/routing) erklärt, wie die Software Routen berechnet und ausführt.

Die Software ermöglicht den Tausch; Herausgeber bleiben für ihre Gutscheinversprechen und Fonds-Verantwortliche für ihre veröffentlichten Regeln verantwortlich. Für die Nutzung der öffentlichen App gelten die [Nutzungsbedingungen](/de/governance/terms).
