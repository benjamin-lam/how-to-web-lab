# HOW-TO-WEB – Vertragsprüfung und WIP

Prüfstand: 27.12.2026, ergänzt um die zweisprachige Darstellung am selben Tag. Diese Datei hält Befunde der lokalen Portfolio-Demo fest, nicht eine Konformitäts- oder Sicherheitszusage. Statuswerte: `PASS`, `NOT_TESTED`, `NOT_APPLICABLE`.

## Zweisprachige Darstellung

- Entscheidung: Deutsch bleibt in `index.html` und `stadtteilfest.html`. Englisch ist eine vollständige parallele Darstellung in `en/index.html` und `en/stadtteilfest.html`. Gestaltung, CSS-Grafiken, fiktive Projekttitel (Hallo Nachbarschaft!, Zwischenzeilen, Studio Ton) und das nicht sendende Kontaktformular bleiben erhalten. Die gestaltete Schrift auf den Konzeptflächen bleibt Deutsch und ist auf der englischen Fallseite als Teil der Identität benannt.
- Sprachwechsel sind echte Links im bestehenden Hinweisbalken, nicht ein neues Menü. Die aktive Sprache hat `aria-current="true"`; der Linktext trägt `lang`/`hreflang`. Der sichtbare Schrägstrich ist `aria-hidden`. Relative `link rel="alternate"` benennen nur vorhandene Dateien. Keine Canonical-, Open-Graph- oder JSON-LD-Daten, weil weiterhin keine öffentliche URL festgelegt ist.
- Vertragslücke: `python3 tools/how-to-web.py resolve "Sprache"` meldete keine passende ID (`Begriff nicht eindeutig`, mögliche IDs: keine). Dasselbe gilt für Mehrsprachigkeit und Internationalisierung im Begriffsindex. Ein Entwurf wurde nicht gepinnt. Umgesetzt wurde die Anforderung aus `website-foundation`, Titel und `html lang` an den Inhalt anzupassen, zusammen mit den bereits gepinnten Verträgen `navbar` und `form-submission`.
- `script.js` bleibt ohne Fetch, XHR, Storage oder Beacon. Der Abschlusstext kommt aus `data-done`, damit beide Sprachen dasselbe Skript nutzen. Detailseiten laden das Skript nicht.

Nachweise dieser Erweiterung, nicht als Ersatz für die offenen Kriterien unten:

| Prüfung | Ergebnis |
|---|---|
| `python3 tools/how-to-web.py verify` | `INTEGRITY_OK`, `profile_present: true`. Hashes unverändert: `website-foundation` `a96b0ae0eec8a7fd120895bbb948d7cb9a24f11467b0b7d98a8219d241dc5bd0`, `form-submission` `1c2078b54af2299eaac596b14bd54b3e998ddff06d1c0c0bcd008918d9ca9da7`, `navbar` `f7925443309ff55491bb7ace8ebf17591286e270caecb83d4d81a72f081529c3`. |
| `python3 tools/how-to-web.py resolve "Navigation" "Formular" "Website Foundation"` | Lokal aus den Pins aufgelöst, ohne neue Bibliotheksversion. |
| `python3 tools/check-portfolio.py` | `PORTFOLIO_CHECK_OK`: vier Seiten, Sprachlinks, ein `main#inhalt`, Formular ohne `name`, Methode `dialog`, keine Speicher-APIs im Skript, Design-Tokens vorhanden. |
| `node --check script.js`, `python3 -m json.tool how-to-web.config.json`, `git diff --check` | Erfolgreich. |
| Chromium, `python3 -m http.server 8765` | Alle vier Seiten geladen. Sprachwechsel, Konzeptstudienlink, Brotkrumenrückweg und englischer Kontakt-CTA geprüft. `html lang` war `de` bzw. `en`. |
| Überlauf 320/768/1280 CSS-Pixel | Auf allen vier Seiten `scrollWidth` gleich der gesetzten Breite, keine überstehenden Elemente in der Messung. |
| Zielgrößen | Sprach-, Hauptnavigations-, Footer-, Detail- und Aktionslinks mindestens 24 CSS-Pixel hoch und breit bei diesen drei Breiten. |
| Kontrast der neuen Bannerlinks | Weiß `#ffffff` auf `#2f496b`: 9,19:1. Trennzeichen `#d9e5f4` auf `#2f496b`: 7,20:1. Keine Prüfung aller Zustände. |
| Formular Deutsch und Englisch | Gültiger Submit: passende Statusmeldung, Felder geleert, `FormData` leer, keine Storage-Keys, URL unverändert. Leerer Submit fokussiert `#name` und meldet keinen Erfolg. |
| Sprunglink | Tab, dann Enter, auf Deutsch und Englisch: Fokus auf `main#inhalt`, Umriss `solid`. |
| Ressourcen | Detailseite forderte lokal nur `styles.css` an. Der erste Startseitenlauf meldete zusätzlich den bestehenden Favicon-404; das ist kein neuer Datenfluss. |

Nicht erneut geprüft und weiterhin offen: echte 200%-Textvergrößerung, 200%-Zoom, 400%-Reflow, vollständige Kontrastmatrix, Screenreader, Touch, reproduzierbare Performance-Messung, Hosting und Rechtsfragen. A01 bleibt für die geprüften DOM-Fakten beider Sprachen `PASS`; A03, A05, A06, A10, A11 und A12 bleiben in den unten genannten Grenzen.

## Projektentscheidungen

- Die Quelle [HOW-TO-WEB](https://blame76.github.io/how-to-web/) wurde gelesen. Die [Integrationsanleitung](https://blame76.github.io/how-to-web/integration/) beschreibt Agentenregel, Profil, Resolver, gehashte Vertrags-Snapshots und kriteriumsbezogene Nachweise.
- Die Website ist statisches HTML/CSS/JavaScript. Auf ausdrücklichen Wunsch wurde das Grün-/Limett-Farbsystem auf Dunkelblau/Hellblau umgestellt; die Profil-Tokens spiegeln dies wider. Die bestehende Struktur, Verträge und das orangefarbene Akzentsystem blieben erhalten. Frameworks, Pakete, Backend und externe Assets wurden nicht ergänzt.
- `stadtteilfest.html` ergänzt eine Detailseite für die fiktive Stadtteilfest-Konzeptstudie; die Startseite verlinkt direkt dorthin. Idee, Arbeiten und mögliche Anwendungen sind ausdrücklich als fiktive Konzeptvisualisierungen gekennzeichnet.
- Das vom HOW-TO-WEB-Projekt bereitgestellte Python-Resolver-Skript wurde vor der Installation eingesehen; lokale SHA-256: `bcbbff77f0b9ee822831464bcceaaab909859a8d3d8ed763afe99ad488d61cfe`.
- Festgelegt und lokal gespeichert: `website-foundation` (SHA-256 `a96b0ae0eec8a7fd120895bbb948d7cb9a24f11467b0b7d98a8219d241dc5bd0`), `form-submission` (`1c2078b54af2299eaac596b14bd54b3e998ddff06d1c0c0bcd008918d9ca9da7`) und `navbar` (`f7925443309ff55491bb7ace8ebf17591286e270caecb83d4d81a72f081529c3`). Vollständige bytegenaue UTF-8-Verträge, Status und Quellen stehen in `how-to-web.lock.json`; alle drei IDs wurden über den Vertragsindex aufgelöst. Die zwei `ready-for-review`-Verträge erfordern fachliche Prüfung.
- `page-metadata` wurde nicht gepinnt: Es gibt weder eine öffentliche oder kanonische URL noch eine Deploymententscheidung. Die bestehende Dokumentbeschreibung bleibt vorhanden. Canonical-, Open-Graph-, JSON-LD- und Agenten-Metadaten dürfen nicht ohne wahre Seitenfakten ergänzt werden; diese Entscheidung ist bei Veröffentlichung neu zu treffen.
- HOW-TO-WEB half konkret, die Fokusweitergabe des Sprunglinks, Mindestgröße der Navigationsziele, Textkontrast, Formular-Datenfluss und notwendige Prüfgrenzen zu identifizieren. Die Baseline selbst sagt ausdrücklich, dass sie keine Konformitäts- oder Sicherheitszertifizierung ist.

## Website Foundation

Quelle/Hash: `website-foundation`, siehe oben. Kriterien aus der gepinnten `build_dna.acceptance`:

| Kriterium | Status | Nachweis / Grenze |
|---|---|---|
| A01 Semantik, Titel, Sprache und Landmarks | PASS | Chromium DOM und Accessibility Snapshot: passende Seitentitel, je ein sichtbares `main`, `header`/benannte `nav`/`main`/`footer`. Nach der Erweiterung gilt das für `lang="de"` und `lang="en"`; die Sprachnavigation ist zusätzlich benannt. Die Detailseiten haben eine benannte Breadcrumb-Navigation und `aria-current="page"`. Hauptnavigationen nutzen native `ul`/`li`-Linklisten; Abschnitte haben Überschriften. |
| A02 Header/Footer und interne Ziele | PASS | In beiden Dokumenten aufgelöste Fragmentziele und lokale Seitenlinks; Startseite führt über „Die Konzeptstudie ansehen“ zur Detailseite, Breadcrumb und CTAs führen zurück zur Startseite bzw. deren Abschnitten. Marken sind echte Links. |
| A03 Überschriftenhierarchie und vergrößerte/lange Inhalte | NOT_TESTED | Eine H1, Abschnitts-H2 und Projekt-H3 im DOM geprüft. Lange Inhalte und tatsächliche 200%-Textvergrößerung nicht getestet. |
| A04 Tastatur, Sprunglink und Fokus | PASS | Mit Tab erreicht, mit Enter aktiviert: URL wechselt auf `#inhalt`, `main[tabindex="-1"]` erhält Fokus und sichtbaren 2px-Fokusrahmen. Vorwärts-/Rückwärts-Tabfolge bis zum Kontaktformular und Footerlink manuell durchlaufen. Es gibt keine Dialoge oder Menüs mit Escape-Verhalten. |
| A05 Responsive Layout/Reflow | NOT_TESTED | Beide Seiten bei 320, 768 und 1280 CSS-Pixeln auf horizontalen Überlauf geprüft; jeweils keine Überbreite. Reflow unter echter 200%-Textvergrößerung und 400%-Browserzoom nicht geprüft. |
| A06 Gestaltungssystem, Kontrast, Bewegung | NOT_TESTED | Zentrale Farben liegen als CSS-Variablen vor. Für die neue Palette gemessene Einzelpaare: Tinte `#252a35` auf Papier `#f7f8fc`: 13,54:1; Dunkelblau `#2f496b` auf Koralle `#f2a58c`: 4,61:1; Dunkelblau auf Hellblau `#d9e5f4`: 7,20:1; Akzent `#a3462b` auf Papier: 5,71:1; Fließtext `#596775` auf Abschnittsfläche `#eef1f6`: 5,12:1. Frühere Kontrastwerte stehen in der damaligen Prüfnotiz und gelten nicht für das neue Farbsystem. Das ist keine Prüfung aller Text-/Zustandskombinationen; reduzierte Bewegung und sämtliche Fokus-/Fehlerzustände wurden nicht erneut vollständig geprüft. |
| A07 Bilder und Medien | PASS | Projektillustrationen und Detailseiten-Anwendungsansichten sind lokale CSS-Grafiken ohne Bilddateien oder externe Medien; jede ist als `role="img"` mit zweckbezogener Beschriftung exponiert. Keine fremden Referenzfotos oder Ressourcen. |
| A08 Links, Buttons und Bedienflächen | PASS | Native Links/Submitbutton, Detailseitenlink, Breadcrumb, Rücksprung- und Kontakt-CTA geprüft. Navigations- und HOW-TO-WEB-Footerlinks haben bei 320 CSS-Pixeln mindestens 24px Höhe; übrige wichtige Schaltflächen sind größer. Tastaturfokus sichtbar. |
| A09 Formulareingaben/Validierung | PASS | Labels sind per `for`/`id` zugeordnet, beide Felder sind erforderlich. Leerer Submit blockiert nativ und fokussiert das erste Feld. Bei gültigen lokalen Demo-Eingaben bleibt `FormData` leer, Felder haben keine `name`-Attribute, keine Speicher-Keys entstanden und nach Submit erschien der Hinweis, dass nichts versendet/gespeichert wurde. |
| A10 Lade-, Fehler-, Leer- und Erfolgszustände | NOT_APPLICABLE | Es gibt keine asynchronen oder potenziell leeren Funktionen und keinen Dienst. Der Kontakttext bezeichnet ausdrücklich nur den lokalen Demo-Abschluss; es wird kein Nachrichtenversand-Erfolg behauptet. |
| A11 Performance und Layoutstabilität | NOT_TESTED | Lokaler Chromium-Lauf bestätigte Navigation auf beiden HTML-Seiten und lokale Stylesheet-/Skriptanforderungen; keine externe Herkunft im Netzwerküberblick. Keine reproduzierbare Vergleichsmessung, belastbare LCP/INP/CLS-Messung oder Felddaten. |
| A12 Sicherheit und Datenschutz | NOT_TESTED | Datenfluss im Clientcode geprüft: keine Fetch-/XHR-/Form-Übertragung und keine Speicherung; Netzwerküberblick zeigte lokale HTML/CSS/JS-Anfragen. Kontaktwerte sind nur flüchtig im Browser und werden bei gültigem Demo-Submit geleert. Secret-Scan fand keine Secrets; CodeQL (Python/JavaScript) fand null Alerts. Hosting, HTTPS, Servergrenzen, rechtliche Fragen und Produktionskonfiguration sind nicht geprüft. |
| A13 Kriterienmapping | PASS | Dieses Dokument ordnet alle Baseline-Kriterien samt Status und Nachweis/Grund zu. |
| A14 Beispieländerung und Regression | PASS | Die drei gepinnten Vertrags-Hashes blieben nach der Farbumstellung und nach der zweisprachigen Erweiterung stabil; `verify` lief ohne Integritätsfehler. Linkziele, Überläufe bei 320/768/1280 CSS-Pixeln, Fallseiten-Rücknavigation und das lokale Kontakt-Demoformular wurden in beiden Sprachen geprüft; offene Kriterien bleiben aufgeführt. |

## Vertrag `navbar`

Quelle/Hash: `navbar`, siehe oben.

| Kriterium | Status | Nachweis / Grenze |
|---|---|---|
| A01 Globale Ziele sind echte erreichbare Links | PASS | Header-Links zeigen auf vorhandene Seitenabschnitte. |
| A02 Marken-/Startziel ist ein Link | PASS | Wortmarke verlinkt auf `#start`. |
| A03 Aktuelle Seite programmatisch markiert | NOT_APPLICABLE | Die Hauptnavigation repräsentiert drei Portfolioabschnitte; die Detailseite ist kein eigener Eintrag darin. Der Breadcrumb kennzeichnet den aktuellen Detailseiteneintrag mit `aria-current="page"`. |
| A04 Disclosure-Zustände | NOT_APPLICABLE | Keine Untermenüs oder Disclosure-Gruppen. |
| A05 Tab/Shift+Tab | PASS | Native Links wurden mit Tab erreicht; Shift+Tab ging geordnet zurück. |
| A06 Escape bei geöffnetem Menü | NOT_APPLICABLE | Es gibt kein aufklappbares oder mobiles Menü. |
| A07 Labels, Ziele und Reihenfolge über Layouts | PASS | Auf den deutschen und englischen Seiten bleiben die drei Hauptlinks in gleicher Reihenfolge und mit denselben Abschnittszielen. Der Sprachwechsel ist eine eigene benannte Navigation und ändert diese Reihenfolge nicht. |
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
| A08 Aufgabe als erledigt melden | PASS | Deutsch: „Demo abgeschlossen: Es wurde nichts versendet oder gespeichert.“ Englisch: „Demo complete: Nothing was sent or stored.“ Beides nennt nur den Demo-Abschluss und keine gesendete Nachricht. |
| A09 Ungewisser Netzwerk-Ausgang | NOT_APPLICABLE | Kein Netzwerkvorgang. |
| A10 Wiederholungsverhalten | PASS | Keine Wiederholung oder automatische Übertragung; kein Empfänger. |
| A11 Zugängliche dynamische Statusmeldung | PASS | `role="status"` und `aria-live="polite"`; gültiger Klick löste die sichtbare, programmatische Meldung aus. |
| A12 320px und 200% Zoom | NOT_TESTED | Formular/Seite ohne Seitenüberlauf bei 320px; echte 200%-Zoomprüfung nicht verfügbar. |

## Tatsächlich ausgeführte Prüfungen

- `python3 tools/how-to-web.py init --dry-run` vor der Einrichtung, danach `python3 tools/how-to-web.py init`; vorhandene Agentenregel/Profil wurden zuvor nicht festgestellt.
- `python3 tools/how-to-web.py pin id:website-foundation id:form-submission id:navbar`; IDs, Status und Hash wurden gegen den HOW-TO-WEB-Index geprüft. `python3 tools/how-to-web.py verify` meldete `INTEGRITY_OK`, `profile_present: true`; anschließend `resolve` aus den lokalen Pins.
- `python3 -m json.tool how-to-web.config.json`, `node --check script.js` und `git diff --check` erfolgreich.
- Lokaler Python-HTTP-Server und Chromium: beide Seiten geladen; Detailseitenlink und Breadcrumb-Rückweg geklickt, Semantik und Skiplink-Ziel geprüft; Formular blieb lokal und meldete korrekt den Demo-Abschluss. Keine JS-Konsolenfehler. Netzwerkübersicht zeigte nur lokale Seiten-/Stylesheet-/Skriptanfragen. Bei Breiten 320/768/1280 CSS-Pixeln kein Seitenüberlauf auf beiden Seiten.
- Relevante CSS-Kontrastpaare der neuen Farbpalette wurden mit WCAG-Relativluminanz-Formel per Python geprüft; ausgewählte Werte sind oben aufgeführt. Kein vollständiger Accessibility-Audit oder Axe-Lauf.
- Secret-Scanner fand in den geänderten Dateien keine Secrets; CodeQL (Python/JavaScript) fand null Alerts. Diese Werkzeuge ersetzen keine fachlichen Security-/Accessibility-Prüfungen.

## Offene Prüfungen und nächste Schritte

- Echte 200%-Textvergrößerung, 200%-Zoom und 400%-Reflow mit einem geeigneten Desktop-Ausgangsviewport durchführen; lange Inhalte dabei prüfen.
- Vollständige Farb-/Kontrastprüfung sämtlicher Zustände, reduzierte Bewegung, Touchinteraktion sowie assistive Technologien/Screenreader prüfen.
- Reproduzierbaren Performance-Labtest mit festgehaltenem Browser, Gerät, Viewport, Netzwerk und Messwerkzeug wiederholen; Layoutverschiebungen/INP sowie gegebenenfalls Felddaten getrennt bewerten.
- Vor öffentlichem Deployment öffentliche und kanonische URL fachlich festlegen; dann entscheiden, ob `page-metadata` gepinnt und wahre Vorschau-/Strukturdaten ergänzt werden. Hosting, HTTPS und Serverkonfiguration gesondert prüfen.
- Wird aus der Kontakt-Demo ein echter Anfragenkanal, erst Empfänger, Datenschutz/Datenaufbewahrung, Servervalidierung, Zustandsfehler, Duplikate/Wiederholung und zugängliche Recovery klären. Der jetzige Code sendet nichts und darf nicht als betriebsbereites Kontaktformular ausgegeben werden.
- Die Verträge haben den HOW-TO-WEB-Reifegrad „ready-for-review“ und die Bibliotheksseite weist auf Grenzen unabhängiger Prüfungen hin. Das Ergebnis ist keine pauschale WCAG-, Sicherheits-, Rechts- oder Produktionszusage.
