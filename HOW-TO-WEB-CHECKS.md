# HOW-TO-WEB – Vertragsprüfung und WIP

Prüfstand: 27.12.2026. Diese Datei hält Befunde der lokalen Portfolio-Demo fest, nicht eine Konformitäts- oder Sicherheitszusage. Statuswerte: `PASS`, `NOT_TESTED`, `NOT_APPLICABLE`.

## Projektentscheidungen

- Die Quelle [HOW-TO-WEB](https://blame76.github.io/how-to-web/) wurde gelesen. Die [Integrationsanleitung](https://blame76.github.io/how-to-web/integration/) beschreibt Agentenregel, Profil, Resolver, gehashte Vertrags-Snapshots und kriteriumsbezogene Nachweise.
- Die Website ist statisches HTML/CSS/JavaScript. Vorhandene Architektur und Farbtokens wurden erhalten; für lesbaren Akzenttext kam `--orange-ink` hinzu. Frameworks, Pakete, Backend und externe Assets wurden nicht ergänzt.
- Das vom HOW-TO-WEB-Projekt bereitgestellte Python-Resolver-Skript wurde vor der Installation eingesehen; lokale SHA-256: `bcbbff77f0b9ee822831464bcceaaab909859a8d3d8ed763afe99ad488d61cfe`.
- Festgelegt und lokal gespeichert: `website-foundation` (SHA-256 `a96b0ae0eec8a7fd120895bbb948d7cb9a24f11467b0b7d98a8219d241dc5bd0`), `form-submission` (`1c2078b54af2299eaac596b14bd54b3e998ddff06d1c0c0bcd008918d9ca9da7`) und `navbar` (`f7925443309ff55491bb7ace8ebf17591286e270caecb83d4d81a72f081529c3`). Vollständige bytegenaue UTF-8-Verträge, Status und Quellen stehen in `how-to-web.lock.json`; alle drei IDs wurden über den Vertragsindex aufgelöst. Die zwei `ready-for-review`-Verträge erfordern fachliche Prüfung.
- `page-metadata` wurde nicht gepinnt: Es gibt weder eine öffentliche oder kanonische URL noch eine Deploymententscheidung. Die bestehende Dokumentbeschreibung bleibt vorhanden. Canonical-, Open-Graph-, JSON-LD- und Agenten-Metadaten dürfen nicht ohne wahre Seitenfakten ergänzt werden; diese Entscheidung ist bei Veröffentlichung neu zu treffen.
- HOW-TO-WEB half konkret, die Fokusweitergabe des Sprunglinks, Mindestgröße der Navigationsziele, Textkontrast, Formular-Datenfluss und notwendige Prüfgrenzen zu identifizieren. Die Baseline selbst sagt ausdrücklich, dass sie keine Konformitäts- oder Sicherheitszertifizierung ist.

## Website Foundation

Quelle/Hash: `website-foundation`, siehe oben. Kriterien aus der gepinnten `build_dna.acceptance`:

| Kriterium | Status | Nachweis / Grenze |
|---|---|---|
| A01 Semantik, Titel, Sprache und Landmarks | PASS | Chromium DOM und Accessibility Snapshot: passender Titel, `lang="de"`, genau ein sichtbares `main`, `header`/benannte `nav`/`main`/`footer`; Navigation nutzt eine native `ul`/`li`-Linkliste, Abschnitte haben Überschriften. |
| A02 Header/Footer und interne Ziele | PASS | Alle internen `href="#…"`-Ziele existieren. Marke ist echter Link. Eine einzelne Seite mit Abschnittslinks hat keine programmatisch markierte „aktuelle Seite“. |
| A03 Überschriftenhierarchie und vergrößerte/lange Inhalte | NOT_TESTED | Eine H1, Abschnitts-H2 und Projekt-H3 im DOM geprüft. Lange Inhalte und tatsächliche 200%-Textvergrößerung nicht getestet. |
| A04 Tastatur, Sprunglink und Fokus | PASS | Mit Tab erreicht, mit Enter aktiviert: URL wechselt auf `#inhalt`, `main[tabindex="-1"]` erhält Fokus und sichtbaren 2px-Fokusrahmen. Vorwärts-/Rückwärts-Tabfolge bis zum Kontaktformular und Footerlink manuell durchlaufen. Es gibt keine Dialoge oder Menüs mit Escape-Verhalten. |
| A05 Responsive Layout/Reflow | NOT_TESTED | Seitenbreite gegen horizontales Überlaufen bei 320, 768 und 1280 CSS-Pixeln geprüft; jeweils keine Überbreite. Reflow unter echter 200%-Textvergrößerung und 400%-Browserzoom nicht geprüft. |
| A06 Gestaltungssystem, Kontrast, Bewegung | NOT_TESTED | Zentrale Farben liegen als CSS-Variablen vor. Einzelmessungen nach Anpassung: `--orange-ink` `#a3462b` auf Papier `#f7f6ef`: 5,59:1; Tinte `#252923` auf Magazin-Orange `#ed7d57`: 5,40:1; Festivalgrün `#304e40` auf `#f2a58c`: 4,60:1; Projektlabel `#62665d` auf `#eeefe6`: 5,07:1; Limette `#d8e98c` auf Grün `#344f42`: 6,81:1. Zuvor zu schwacher heller Magazintext und orangefarbener großer Akzenttext wurden korrigiert. Das ist keine Prüfung aller Text-/Zustandskombinationen; reduzierte Bewegung und sämtliche Fokus-/Fehlerzustände wurden nicht erneut vollständig geprüft. |
| A07 Bilder und Medien | PASS | Die drei Projektillustrationen sind lokale CSS-Grafiken ohne Bilddateien oder externe Medien; jede Abbildung ist als `role="img"` mit zweckbezogener Beschriftung exponiert. Keine fremden Referenzfotos oder Ressourcen. |
| A08 Links, Buttons und Bedienflächen | PASS | Native Links/Submitbutton und interne Ziele geprüft. Navigations- und HOW-TO-WEB-Footerlink haben bei 320 CSS-Pixeln mindestens 24px Höhe; übrige wichtige Schaltfläche ist größer. Tastaturfokus sichtbar. |
| A09 Formulareingaben/Validierung | PASS | Labels sind per `for`/`id` zugeordnet, beide Felder sind erforderlich. Leerer Submit blockiert nativ und fokussiert das erste Feld. Bei gültigen lokalen Demo-Eingaben bleibt `FormData` leer, Felder haben keine `name`-Attribute, keine Speicher-Keys entstanden und nach Submit erschien der Hinweis, dass nichts versendet/gespeichert wurde. |
| A10 Lade-, Fehler-, Leer- und Erfolgszustände | NOT_APPLICABLE | Es gibt keine asynchronen oder potenziell leeren Funktionen und keinen Dienst. Der Kontakttext bezeichnet ausdrücklich nur den lokalen Demo-Abschluss; es wird kein Nachrichtenversand-Erfolg behauptet. |
| A11 Performance und Layoutstabilität | NOT_TESTED | Ein einzelner lokaler Chromium-Lab-Durchlauf bei 1280px über `python3 -m http.server 8000`: Navigation Timing 84ms; Netzwerküberblick nur lokale HTML/CSS/JS-Anfragen. Quelldateien: HTML 7367B, CSS 10106B, JS 291B. Keine reproduzierbare Vergleichsmessung, keine belastbare LCP/INP/CLS-Messung, keine Felddaten. |
| A12 Sicherheit und Datenschutz | NOT_TESTED | Datenfluss im Clientcode geprüft: keine Fetch-/XHR-/Form-Übertragung und keine Speicherung; Netzwerküberblick zeigte lokale HTML/CSS/JS-Anfragen. Kontaktwerte sind nur flüchtig im Browser und werden bei gültigem Demo-Submit geleert. Secret-Scan fand keine Secrets; CodeQL (Python/JavaScript) fand null Alerts. Hosting, HTTPS, Servergrenzen, rechtliche Fragen und Produktionskonfiguration sind nicht geprüft. |
| A13 Kriterienmapping | PASS | Dieses Dokument ordnet alle Baseline-Kriterien samt Status und Nachweis/Grund zu. |
| A14 Beispieländerung und Regression | PASS | Die drei gepinnten Vertrags-Hashes blieben stabil und `verify` lief nach Pinning ohne Integritätsfehler. Betroffene manuelle Browserchecks sowie HTML/JS-Prüfungen wurden nach den kleinen UI-Anpassungen erneut ausgeführt; offene Kriterien bleiben aufgeführt. |

## Vertrag `navbar`

Quelle/Hash: `navbar`, siehe oben.

| Kriterium | Status | Nachweis / Grenze |
|---|---|---|
| A01 Globale Ziele sind echte erreichbare Links | PASS | Header-Links zeigen auf vorhandene Seitenabschnitte. |
| A02 Marken-/Startziel ist ein Link | PASS | Wortmarke verlinkt auf `#start`. |
| A03 Aktuelle Seite programmatisch markiert | NOT_APPLICABLE | Eine Seite und Abschnittslinks; keine getrennte aktuelle Seite in der Hauptnavigation. |
| A04 Disclosure-Zustände | NOT_APPLICABLE | Keine Untermenüs oder Disclosure-Gruppen. |
| A05 Tab/Shift+Tab | PASS | Native Links wurden mit Tab erreicht; Shift+Tab ging geordnet zurück. |
| A06 Escape bei geöffnetem Menü | NOT_APPLICABLE | Es gibt kein aufklappbares oder mobiles Menü. |
| A07 Labels, Ziele und Reihenfolge über Layouts | PASS | Ein und dieselben Linkelemente bleiben in der DOM-Reihenfolge; keine alternative Navigationsstruktur. |
| A08 Wesentliche Ziele bei schmaler Ansicht | PASS | Alle Hauptlinks bleiben bei 320px sichtbar und bedienbar. |
| A09 320px ohne horizontalen Überlauf | PASS | `documentElement.scrollWidth` war bei 320px gleich der Viewportbreite. |
| A10 Navigation bei 200% Zoom | NOT_TESTED | Browserzoom-Steuerung war in der verfügbaren Browseroberfläche nicht erreichbar. |
| A11 Zielgrößen | PASS | Header-Hauptlinks und Footer-Baseline-Link jeweils mindestens 24px hoch; Kontaktbutton und Sprunglink größer. |
| A12 Verdeckter Fokus durch sticky/overlay | NOT_APPLICABLE | Es gibt keine fixierte Navigation oder überlagernde Menüs. |
| A13 Sprunglink | PASS | Sprunglink führt zum fokussierbaren Hauptinhalt. |

## Vertrag `form-submission`

Quelle/Hash: `form-submission`, siehe oben. Die vorhandene Interaktion ist ausdrücklich kein echter Formularversand.

| Kriterium | Status | Nachweis / Grenze |
|---|---|---|
| A01 Zweck und Nebenwirkungen | PASS | Sichtbarer Hinweis und Profil sagen aus, dass weder Versand noch Speicherung stattfinden. |
| A02 Nutzerkorrigierbare Fehler von Dienstfehlern unterscheiden | NOT_APPLICABLE | Kein Dienst und keine Anfrage; nur native Pflichtfeldprüfung. |
| A03 Maßgebliche serverseitige Validierung | NOT_APPLICABLE | Es gibt keine echte Übertragung oder Serverfunktion. |
| A04 Werte bei Serverkorrektur erhalten | NOT_APPLICABLE | Kein Serverfehlerpfad. Native ungültige Formulareingaben bleiben vor Submit im Formular. |
| A05 Asynchroner Pending-Zustand | NOT_APPLICABLE | Kein asynchroner Submit. |
| A06 Mehrfachauslösung/Fokus während Pending | NOT_APPLICABLE | Kein Pending oder zustandsändernder externer Vorgang. |
| A07 Snapshot während Pending | NOT_APPLICABLE | Keine laufende Anfrage. |
| A08 Aufgabe als erledigt melden | PASS | Status sagt ausschließlich „Demo abgeschlossen“ und unmittelbar dazu, dass nichts versendet/gespeichert wurde. |
| A09 Ungewisser Netzwerk-Ausgang | NOT_APPLICABLE | Kein Netzwerkvorgang. |
| A10 Wiederholungsverhalten | PASS | Keine Wiederholung oder automatische Übertragung; kein Empfänger. |
| A11 Zugängliche dynamische Statusmeldung | PASS | `role="status"` und `aria-live="polite"`; gültiger Klick löste die sichtbare, programmatische Meldung aus. |
| A12 320px und 200% Zoom | NOT_TESTED | Formular/Seite ohne Seitenüberlauf bei 320px; echte 200%-Zoomprüfung nicht verfügbar. |

## Tatsächlich ausgeführte Prüfungen

- `python3 tools/how-to-web.py init --dry-run` vor der Einrichtung, danach `python3 tools/how-to-web.py init`; vorhandene Agentenregel/Profil wurden zuvor nicht festgestellt.
- `python3 tools/how-to-web.py pin id:website-foundation id:form-submission id:navbar`; IDs, Status und Hash wurden gegen den HOW-TO-WEB-Index geprüft. `python3 tools/how-to-web.py verify` meldete `INTEGRITY_OK`, `profile_present: true`; anschließend `resolve` aus den lokalen Pins.
- `python3 -m json.tool how-to-web.config.json`, `node --check script.js` und `git diff --check` erfolgreich.
- Lokaler Python-HTTP-Server und Chromium: sichtbare Hauptstruktur, Navigationsziele, Skiplink-Fokus, Tastaturfolge, Pflichtfeldblockade und Demo-Submit geprüft. Keine JS-Konsolenfehler. Die Netzwerkübersicht zeigte keine externen Anforderungen. Bei Breiten 320/768/1280 CSS-Pixeln kein Seitenüberlauf.
- Relevante CSS-Kontrastpaare wurden mit WCAG-Relativluminanz-Formel per Python geprüft; Werte sind oben aufgeführt. Kein vollständiger Accessibility-Audit oder Axe-Lauf.
- Secret-Scanner fand in den geänderten Dateien keine Secrets; CodeQL (Python/JavaScript) fand null Alerts. Diese Werkzeuge ersetzen keine fachlichen Security-/Accessibility-Prüfungen.

## Offene Prüfungen und nächste Schritte

- Echte 200%-Textvergrößerung, 200%-Zoom und 400%-Reflow mit einem geeigneten Desktop-Ausgangsviewport durchführen; lange Inhalte dabei prüfen.
- Vollständige Farb-/Kontrastprüfung sämtlicher Zustände, reduzierte Bewegung, Touchinteraktion sowie assistive Technologien/Screenreader prüfen.
- Reproduzierbaren Performance-Labtest mit festgehaltenem Browser, Gerät, Viewport, Netzwerk und Messwerkzeug wiederholen; Layoutverschiebungen/INP sowie gegebenenfalls Felddaten getrennt bewerten.
- Vor öffentlichem Deployment öffentliche und kanonische URL fachlich festlegen; dann entscheiden, ob `page-metadata` gepinnt und wahre Vorschau-/Strukturdaten ergänzt werden. Hosting, HTTPS und Serverkonfiguration gesondert prüfen.
- Wird aus der Kontakt-Demo ein echter Anfragenkanal, erst Empfänger, Datenschutz/Datenaufbewahrung, Servervalidierung, Zustandsfehler, Duplikate/Wiederholung und zugängliche Recovery klären. Der jetzige Code sendet nichts und darf nicht als betriebsbereites Kontaktformular ausgegeben werden.
- Die Verträge haben den HOW-TO-WEB-Reifegrad „ready-for-review“ und die Bibliotheksseite weist auf Grenzen unabhängiger Prüfungen hin. Das Ergebnis ist keine pauschale WCAG-, Sicherheits-, Rechts- oder Produktionszusage.
