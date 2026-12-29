# Mara Beispiel – Portfolio-Demo

Eine eigenständig gestaltete, statische Portfolio-Website für eine fiktive Kommunikationsdesignerin. Alle drei Arbeiten sind fiktive Konzeptstudien. Es gibt keine echten Referenzen, Bewertungen, Preise oder Empfängerdaten. Das Kontaktformular ist ausschließlich eine lokale Demonstration: Es versendet und speichert nichts. Die Darstellung ist zweisprachig: Deutsch ist die Standardsprache, Englisch liegt parallel unter `en/`.

## Lokal starten

Im Projektverzeichnis `python3 -m http.server 8000` ausführen und `http://localhost:8000` öffnen. Die englische Fassung liegt unter `http://localhost:8000/en/index.html`. Alternativ können `index.html` und `en/index.html` direkt im Browser geöffnet werden. Der Sprachwechsel im blauen Hinweisbalken verlinkt die jeweilige Gegenseite. Es gibt keine Installation, keinen Build, keine externen Schriftabrufe und keine Projektabhängigkeiten; das Design nutzt lokal verfügbare Schriften.

## Übergabe und WIP

Die deutsche Startseite besteht aus `index.html`, `styles.css` und `script.js`; `stadtteilfest.html` ist die eigene Detailseite zur ersten Konzeptstudie. `en/index.html` und `en/stadtteilfest.html` sind die englischen Gegenstücke und nutzen dieselben Styles und dasselbe Skript. Illustrationen und beispielhafte Anwendungen sind CSS-Grafiken; die gestaltete Schrift auf den Konzeptflächen bleibt Deutsch, weil sie zur fiktiven Identität gehört. Beschreibungen, Navigation, Formular und Seitentitel sind übersetzt. Das Skript unterbindet das Absenden, liest den Abschlusstext aus `data-done` und leert die Eingaben lokal; zusätzlich hat das Formular die Methode `dialog` und die Eingaben keine Namen, damit auch ohne den Handler keine Formulardaten übertragen werden. Es darf ohne eine ausdrücklich beauftragte neue Lösung keine echten Nachrichten versenden.

### Entdeckungen und Entscheidungen

Das Repository enthielt zunächst nur eine kurze README und keine bestehende Anwendung oder Testinfrastruktur. Daher wurde ein einfacher statischer Stack ohne Framework gewählt. Die drei Aufgabenbereiche und Projekte sind bewusst als fiktiv gekennzeichnet. Die Gestaltung und die Texte sind eigene Demo-Inhalte; es wurden keine Kunden oder Aufträge behauptet.

Die Farbgestaltung wurde auf Dunkelblau und Hellblau umgestellt; Koralle/Orange und warme Materialfarben bleiben als eigenständige Akzente erhalten. Die Fallseite ergänzt eine ausdrücklich fiktive Entwurfsidee und CSS-basierte Konzeptansichten, keine echten Aufträge oder produzierten Materialien.

Die Zweisprachigkeit ist eine statische Parallelstruktur statt eines Frameworks oder einer Laufzeitübersetzung. Deutsch bleibt ohne JavaScript vollständig lesbar; Englisch ebenfalls, weil es eigene HTML-Dateien sind. Ein kanonischer HOW-TO-WEB-Vertrag für Sprachwechsel fehlt. Deshalb wurden keine Entwürfe gepinnt. Relative `hreflang`-Angaben benennen die vorhandenen Dateien; eine öffentliche kanonische URL wurde nicht erfunden.

### HOW-TO-WEB-Baseline

[HOW-TO-WEB](https://blame76.github.io/how-to-web/) ist jetzt als projektlokale, offline prüfbare Grundlage eingerichtet:

- `AGENTS.md` enthält die dauerhafte Regel für künftige Agenten.
- `how-to-web.config.json` hält Projektziel, Design-Tokens und Einschränkungen fest.
- `tools/how-to-web.py` ist der geprüfte Python-Resolver ohne Zusatzabhängigkeiten.
- `how-to-web.lock.json` pinnt die vollständigen Verträge `website-foundation`, `form-submission` und `navbar`, jeweils mit Quelle und SHA-256.

Die drei verwendeten Verträge sind kanonisch. Website Foundation und Formularabsenden haben den Reifegrad „ready-for-review“; der Resolver bestätigt nur die Integrität der Snapshots, keine Erfüllung der Website-Kriterien. Kriterien, Ergebnisse, Grenzen und offene Prüfungen stehen in [`HOW-TO-WEB-CHECKS.md`](HOW-TO-WEB-CHECKS.md). Lokal kann die Vertragsbasis mit `python3 tools/how-to-web.py verify` geprüft und mit `python3 tools/how-to-web.py resolve id:website-foundation id:form-submission id:navbar` aufgelöst werden. Verträge bei Änderungen nicht stillschweigend aktualisieren.

### Übergabe

Die HOW-TO-WEB-Prüfung führte zu gezielten Anpassungen: Der Sprunglink fokussiert nun den Hauptinhalt, globale Navigations- und Footerlinks erreichen mindestens 24 CSS-Pixel Höhe, und auffällige Text-/Hintergrundkombinationen wurden kontraststärker gewählt. Das Kontaktformular bleibt eine nicht übertragende Demo. Eine echte öffentliche URL oder ein Deployment wurde nicht vorgegeben; deshalb sind keine Canonical-, Open-Graph- oder strukturierten Daten erfunden worden. Seitenmetadaten und der eigenständige Metadatenvertrag sind bei einer späteren Veröffentlichung neu zu entscheiden.

`python3 tools/check-portfolio.py` prüft die zweisprachige Seitenstruktur, Sprachlinks, Landmarken und die lokale Formularbegrenzung. Das ist keine vollständige Testsuite und keine Barrierefreiheits-, Sicherheits- oder Konformitätszertifizierung. Die lokale Startanleitung steht oben; konkrete Prüfergebnisse stehen in [`HOW-TO-WEB-CHECKS.md`](HOW-TO-WEB-CHECKS.md).

### Unabhängige Prüfgrundlage

Die Prüfinfrastruktur und der Freigabeablauf sind in [QUALITY-BASELINE.md](QUALITY-BASELINE.md) dokumentiert.
