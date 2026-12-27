# Mara Beispiel – Portfolio-Demo

Eine eigenständig gestaltete, statische Portfolio-Website für eine fiktive Kommunikationsdesignerin. Alle drei Arbeiten sind fiktive Konzeptstudien. Es gibt keine echten Referenzen, Bewertungen, Preise oder Empfängerdaten. Das Kontaktformular ist ausschließlich eine lokale Demonstration: Es versendet und speichert nichts.

## Lokal starten

Im Projektverzeichnis `python3 -m http.server 8000` ausführen und `http://localhost:8000` öffnen. Alternativ kann `index.html` direkt im Browser geöffnet werden. Es gibt keine Installation, keinen Build, keine externen Schriftabrufe und keine Projektabhängigkeiten; das Design nutzt lokal verfügbare Schriften.

## Übergabe und WIP

Die Website besteht aus `index.html`, `styles.css` und `script.js`. Inhalte und Projektbeschreibungen stehen im HTML, die Illustrationen sind CSS-Grafiken. Das Skript unterbindet das Absenden und leert die Eingaben lokal; zusätzlich hat das Formular die Methode `dialog` und die Eingaben keine Namen, damit auch ohne den Handler keine Formulardaten übertragen werden. Es darf ohne eine ausdrücklich beauftragte neue Lösung keine echten Nachrichten versenden.

### Entdeckungen und Entscheidungen

Das Repository enthielt zunächst nur eine kurze README und keine bestehende Anwendung oder Testinfrastruktur. Daher wurde ein einfacher statischer Stack ohne Framework gewählt. Die drei Aufgabenbereiche und Projekte sind bewusst als fiktiv gekennzeichnet. Die Gestaltung und die Texte sind eigene Demo-Inhalte; es wurden keine Kunden oder Aufträge behauptet.

### HOW-TO-WEB: offen

Die vorgesehene dauerhafte Qualitätsbaseline ist [HOW-TO-WEB](https://blame76.github.io/how-to-web/). Der Zugriff auf diese Adresse scheiterte während der Umsetzung sowohl beim Seitenabruf (DNS-Auflösung fehlgeschlagen) als auch im Browser (`ERR_BLOCKED_BY_CLIENT`). Die tatsächlichen Integrationsvorgaben und Qualitätskriterien konnten deshalb nicht eingesehen werden. Der Link in der Website und diese Dokumentation halten die Quelle sichtbar, **ersetzen aber keine Integration und keinen Konformitätsnachweis**. Konkrete Hilfe durch HOW-TO-WEB kann bislang nicht behauptet werden; ob dort benötigte Informationen fehlen, ist unbekannt.

Für den nächsten Coding-Agenten: Sobald die Quelle erreichbar ist, ihre tatsächlichen Vorgaben ermitteln, die passende dauerhafte und überprüfbare Integration einrichten und bei späteren Änderungen erhalten. Bis dahin bleibt diese Anforderung offen; weder die eigenen Gestaltungsentscheidungen noch lokale Prüfungen sind als HOW-TO-WEB-Konformität zu verstehen. Falls der Zugriff weiter gesperrt ist, den Inhalt oder Zugang bei der auftraggebenden Person erfragen.

### Prüfungen und offene Fragen

Am 27.12.2026 wurde die Seite über den lokalen Python-Server in Chromium geöffnet. Die Navigation zu „Arbeiten“, die drei Projektkarten und das Kontaktformular wurden überprüft. Bei einem ausgefüllten Formular erschienen die Demo-Rückmeldung und leere Eingabefelder; in der Netzwerkübersicht erschienen nur die drei ursprünglichen lokalen GET-Anfragen. Local Storage und Session Storage waren leer. Auch nach Entfernen des Submit-Handlers durch Klonen des Formulars führte `requestSubmit()` nicht zur Navigation; `FormData` war leer und es kam keine weitere Netzwerkanfrage hinzu. Bei 375 und 1440 Pixeln Breite entsprach die Dokumentbreite der Fensterbreite; die mobile Seite wurde zusätzlich visuell angesehen. Die Browserkonsole meldete keine Fehler. `node --check script.js` und `git diff --check` liefen ohne Fehler.

Es existiert keine automatisierte Testsuite. Andere Browser, assistive Technologien, eine vollständige Barrierefreiheitsprüfung und die HOW-TO-WEB-Kriterien wurden nicht geprüft. Ein echtes Kontaktziel und eine Verarbeitung personenbezogener Daten sind ausdrücklich nicht Teil dieser Demo.
