# Mara Beispiel – Portfolio-Demo

Eine eigenständig gestaltete, statische Portfolio-Website für eine fiktive Kommunikationsdesignerin. Alle drei Arbeiten sind fiktive Konzeptstudien. Es gibt keine echten Referenzen, Bewertungen, Preise oder Empfängerdaten. Das Kontaktformular ist ausschließlich eine lokale Demonstration: Es versendet und speichert nichts.

## Lokal starten

Im Projektverzeichnis `python3 -m http.server 8000` ausführen und `http://localhost:8000` öffnen. Alternativ kann `index.html` direkt im Browser geöffnet werden. Es gibt keine Installation, keinen Build, keine externen Schriftabrufe und keine Projektabhängigkeiten; das Design nutzt lokal verfügbare Schriften.

## Übergabe und WIP

Die Startseite besteht aus `index.html`, `styles.css` und `script.js`; `stadtteilfest.html` ist die eigene Detailseite zur ersten Konzeptstudie. Illustrationen und beispielhafte Anwendungen sind CSS-Grafiken. Das Skript unterbindet das Absenden und leert die Eingaben lokal; zusätzlich hat das Formular die Methode `dialog` und die Eingaben keine Namen, damit auch ohne den Handler keine Formulardaten übertragen werden. Es darf ohne eine ausdrücklich beauftragte neue Lösung keine echten Nachrichten versenden.

### Entdeckungen und Entscheidungen

Das Repository enthielt zunächst nur eine kurze README und keine bestehende Anwendung oder Testinfrastruktur. Daher wurde ein einfacher statischer Stack ohne Framework gewählt. Die drei Aufgabenbereiche und Projekte sind bewusst als fiktiv gekennzeichnet. Die Gestaltung und die Texte sind eigene Demo-Inhalte; es wurden keine Kunden oder Aufträge behauptet.

Die Farbgestaltung wurde auf Dunkelblau und Hellblau umgestellt; Koralle/Orange und warme Materialfarben bleiben als eigenständige Akzente erhalten. Die Fallseite ergänzt eine ausdrücklich fiktive Entwurfsidee und CSS-basierte Konzeptansichten, keine echten Aufträge oder produzierten Materialien.

### HOW-TO-WEB-Baseline

[HOW-TO-WEB](https://blame76.github.io/how-to-web/) ist jetzt als projektlokale, offline prüfbare Grundlage eingerichtet:

- `AGENTS.md` enthält die dauerhafte Regel für künftige Agenten.
- `how-to-web.config.json` hält Projektziel, Design-Tokens und Einschränkungen fest.
- `tools/how-to-web.py` ist der geprüfte Python-Resolver ohne Zusatzabhängigkeiten.
- `how-to-web.lock.json` pinnt die vollständigen Verträge `website-foundation`, `form-submission` und `navbar`, jeweils mit Quelle und SHA-256.

Die drei verwendeten Verträge sind kanonisch. Website Foundation und Formularabsenden haben den Reifegrad „ready-for-review“; der Resolver bestätigt nur die Integrität der Snapshots, keine Erfüllung der Website-Kriterien. Kriterien, Ergebnisse, Grenzen und offene Prüfungen stehen in [`HOW-TO-WEB-CHECKS.md`](HOW-TO-WEB-CHECKS.md). Lokal kann die Vertragsbasis mit `python3 tools/how-to-web.py verify` geprüft und mit `python3 tools/how-to-web.py resolve id:website-foundation id:form-submission id:navbar` aufgelöst werden. Verträge bei Änderungen nicht stillschweigend aktualisieren.

### Übergabe

Die HOW-TO-WEB-Prüfung führte zu gezielten Anpassungen: Der Sprunglink fokussiert nun den Hauptinhalt, globale Navigations- und Footerlinks erreichen mindestens 24 CSS-Pixel Höhe, und auffällige Text-/Hintergrundkombinationen wurden kontraststärker gewählt. Das Kontaktformular bleibt eine nicht übertragende Demo. Eine echte öffentliche URL oder ein Deployment wurde nicht vorgegeben; deshalb sind keine Canonical-, Open-Graph- oder strukturierten Daten erfunden worden. Seitenmetadaten und der eigenständige Metadatenvertrag sind bei einer späteren Veröffentlichung neu zu entscheiden.

Es gibt weiterhin keine automatisierte Projekt-Testsuite. Die lokale Startanleitung steht oben; dokumentierte Browserprüfungen sind keine vollständige Barrierefreiheits-, Sicherheits- oder Konformitätszertifizierung.
