# Luca Franco

**Unabhängiger Forscher für KI-Zuverlässigkeit und Softwareverifikation**  
Raum Nürnberg · KI-gestützte Forschung · Offen für bezahlte Pilotprojekte

Ich untersuche, wo KI-Agenten und ihre Software trotz bestandener Tests falsche Ergebnisse liefern. Dazu suche ich das kleinste Beispiel, an dem sich der Fehler zuverlässig zeigen lässt. Daraus entwickle ich einen Test, der auch bei der nächsten Version noch greift.

> **Kann die Gesamtsumme stimmen, obwohl beide Einzelwerte falsch sind?**  
> Im Beispiel aus dem OpenAI Agents SDK verbrauchten zwei parallele Agenten 10 und 200 Eingabetokens. Das SDK konnte insgesamt korrekt 210 melden und zugleich jedem Agenten 210 zuschreiben. [OpenAI würdigt meine Reproduktion, Diagnose und den Lösungsvorschlag.](https://github.com/openai/openai-agents-python/pull/6323)

<details>
<summary><strong>English · Independent AI Reliability & Software Verification Researcher</strong></summary>

I find failures that pass existing tests. My work spans agent permissions, execution traces and mathematical counterexamples. I use AI-assisted research to turn failures into reproducible cases and regression tests.

Available for paid evaluation pilots. For one agreed agent workflow, I can deliver a reproducible test case, a passing control and an executable check that distinguishes the two. The links below document my contributions and the changes made by project maintainers.

</details>

## Sicherheit und verantwortungsvolle Offenlegung

| Projekt | Öffentlicher Nachweis |
| --- | --- |
| **OpenAI Agents SDK** | OpenAI nennt mich für dieselbe Sicherheitsmeldung in zwei Releases namentlich. Die Korrekturen erschienen in [Python 0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) und [JavaScript 0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1). |
| **Gainium · API-Zugriffsrechte** | Eingeschränkte API-Schlüssel legten die Webhook-Kennungen aller Bots offen. [Veröffentlichte Meldung · Moderate](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-mr6x-5vjg-9vcv) |
| **Gainium · Version 1.134.13** | Gainium hat den Fehler behoben und nennt mich als Melder. [Sicherheitshinweis und Danksagung](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-p9v5-x3f5-cv3f) |

## Codierungstheorie · A(18,6,5)

Wie viele 18-Bit-Wörter mit jeweils fünf Einsen lassen sich so auswählen, dass sich je zwei an mindestens sechs Stellen unterscheiden?

Ausgangspunkt meiner [Rechenstudie](https://github.com/LucaFrancoAtlas/a18-6-5-beweis) ist die Spanne **69 bis 72** aus [Brouwers Tabelle](https://aeb.win.tue.nl/codes/Andw.html). Beide Ergebnisse stehen zur unabhängigen Prüfung.

| Ziel | Stand der Prüfung |
| --- | --- |
| [Obere Schranke 71](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/2) | Das Prüfprotokoll weist 39.176 als unlösbar bestätigte Teilfälle aus. Ob die Zerlegung und die Übersetzung ins Rechenmodell alle Möglichkeiten für 72 Wörter korrekt erfassen, muss noch extern geprüft werden. |
| [Sind 70 Wörter möglich?](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/1) | Die Suche über 65 Startfälle ergab kein Beispiel. Eine unabhängige Wiederholung steht aus. Ein vollständiger Ausschluss von 70 würde den exakten Wert **69** ergeben. |

## Ausgewählte Open-Source-Beiträge

### Google DeepMind · Formal Conjectures

Ich fand [zwei Gegenbeispiele für n = 14 und n = 286](https://github.com/google-deepmind/formal-conjectures/issues/8191) zu einer Vermutung über die Anzahl von Primzahlen in benachbarten Intervallen. Die [übernommene Änderung in Lean](https://github.com/google-deepmind/formal-conjectures/pull/8225) kennzeichnet die Vermutung als widerlegt.

### OpenAI · Agents SDK für Python

Die folgenden Beiträge würdigt der Maintainer unter meinem früheren GitHub-Namen `lucafranco1994pot-cloud`.

| Was unbemerkt blieb | Mein Beitrag |
| --- | --- |
| Die Gesamtsumme verdeckte die falsche Zuordnung von Tokens. | [Ich reproduzierte den Fehler und schlug vor, den Verbrauch je Aufruf getrennt zu erfassen.](https://github.com/openai/openai-agents-python/pull/6323) |
| Ein Test bestand auch dann, wenn beim Abbruch alle gepufferten Ereignisse verloren gingen. | [Ich leerte die Warteschlange gezielt und schlug einen Regressionstest vor.](https://github.com/openai/openai-agents-python/pull/6271) |
| Ein Test akzeptierte eine unzulässige direkte Verbindung zum Endzustand nach der Übergabe an einen anderen Agenten. | [Ich lieferte die konkrete Prüfbedingung und einen Mutationstest.](https://github.com/openai/openai-agents-python/pull/6276) |

## Zusammenarbeit · Evaluation von KI-Agenten

**Bezahltes Pilotprojekt für einen konkreten Arbeitsablauf.** Gemeinsam legen wir fest, welche Zusage der Agent einhalten muss. Ich prüfe beispielsweise, ob eine abgelehnte Aktion auch nach dem Fortsetzen einer Sitzung gesperrt bleibt.

Sie erhalten einen reproduzierbaren Testfall, einen Kontrollfall und eine ausführbare Prüfung mit dokumentiertem Soll- und Istverhalten. Damit lässt sich vor und nach einem Modellwechsel oder Fine-Tuning dieselbe Fähigkeit messen.

[Projektanfrage auf GitHub stellen](https://github.com/LucaFrancoAtlas/LucaFrancoAtlas/issues/new?title=Projektanfrage) · Anfragen sind öffentlich. Bitte keine vertraulichen Daten oder Sicherheitsmeldungen einstellen.
