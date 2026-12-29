# Unabhängige Prüfgrundlage

Das Labor trennt Implementierung und Abnahme. Die bestehenden Prüfungen bleiben fachlich unverändert; die Prüfgrundlage wird per SHA-256 festgehalten. Der Git-Commit der freigegebenen Basis ist der Vertrauensanker, nicht der Hash allein.

## Normaler Implementierungsauftrag

Für Pull Requests gegen die freigegebene Basis prüft GitHub Actions die Hash-Liste aus eben dieser Basis. Änderungen an Prüfskripten, Workflow, Agentenregeln, Projektprofil oder Vertrags-Lock werden abgelehnt, einschließlich neu angelegter Dateien in `tools/` und `.github/`. Die statischen Kandidatendateien werden mit dem **unveränderten** Portfolio-Prüfskript aus der Basis geprüft. Kein HTML oder JavaScript des Kandidaten wird ausgeführt.

Lokal (beide Argumente sind Git-Commits):

```sh
python3 -I tools/check-quality-baseline.py --base main --head HEAD
```

Der Basisstand muss bereits diese Prüfinfrastruktur enthalten. Lokal werden keine uncommitteten Änderungen geprüft.

## Prüfgrundlage bewusst ändern

Prüfänderungen gesondert in einem eigenen Pull Request vorlegen, inklusive Begründung und aktualisierten Hashes. Ein Mensch prüft und genehmigt die neue Basis ausdrücklich. Die bisherige CI bleibt bei einer solchen Änderung absichtlich rot; nur eine separat autorisierte Ausnahme darf die neue Basis freigeben. Änderungen an der Anwendung gehören nicht in diesen Pull Request.

## Betriebsgrenze

Dieser Workflow läuft erst nach seiner erstmaligen Übernahme in die Basis. Damit er verbindlich ist, muss der Repository-Betreiber direkte Pushes und Umgehungen einschränken und den Commit-Status `how-to-web/quality-baseline` als Pflichtprüfung konfigurieren (Quelle: GitHub Actions; aktueller Basisstand erforderlich). Der separate Status-Job ordnet das Ergebnis dem Kandidaten-Commit zu. Nur dieser Job besitzt das Recht, einen Commit-Status zu schreiben; er führt keinen Kandidatencode aus. Die kontrollierte Ausnahme für genehmigte Änderungen der Prüfgrundlage muss bei einem unabhängigen Verantwortlichen liegen. Ein Agent mit administrativen Rechten oder mit Berechtigungen zum Schreiben von Workflows bzw. Commit-Status kann die Grenze andernfalls umgehen oder einen gleichnamigen Status fälschen. Die Rechte müssen entsprechend getrennt werden.

Die Prüfung kontrolliert Integrität und bereits vorhandene statische Kriterien. Sie ist kein vollständiger Sicherheits-, Browser- oder Barrierefreiheitstest. Auch falsche oder unvollständige freigegebene Tests können grün sein.

## Anlass

Die Trennung wurde als Reaktion auf einen fachlichen Einwand im öffentlichen Austausch ergänzt: Wenn der Implementierungsagent seine eigenen Abnahmetests ändern darf, kann er statt der Anwendung den Test reparieren. Die erste Version der Portfolio-Prüfung wurde vom zweiten Agenten selbst angelegt. Diese Weiterentwicklung bewahrt die bestehenden Kriterien und macht ihre unabhängige Freigabe explizit.

Lokal geprüft: reguläre HTML-Änderung wird akzeptiert; fehlerhafte Anwendung, verändertes Prüfskript, Prüfskript plus fehlerhafte Anwendung, Prüfskript plus Hash-Datei, veränderter Workflow und neues Werkzeug werden abgelehnt. Die Integrität der HOW-TO-WEB-Vertragspins blieb erhalten.

<!-- Vorübergehender CI-Funktionstest; nicht zur Übernahme vorgesehen. -->
