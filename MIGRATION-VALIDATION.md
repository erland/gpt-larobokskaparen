# Migreringsverifiering – 1.4.0 / GPT Byggaren 1.7.1

Källrevision: `73ca97c839d27da54354338375c933c6884697ea`; tidigare release v1.3.6. Ingen ny release publicerad.

| Kontroll | Lokalt resultat |
|---|---|
| Originalmotorns självtest (63 filer, SHA-256, installation och sex runtimebyggen) | PASS |
| Kanonisk lint i ren källkatalog | 0 fel, 0 varningar |
| Projektkontrakt, model robustness, current delivery | PASS |
| Sex runtime-ZIP samt projekt och separat Engine, SHA-256 | PASS |
| Modulär arkivparitet, fyra Skills och Claude start-router | PASS |
| Samtliga projektspecifika regressionstestskript | PASS |
| Isolerad bokprojektinitiering, integritet och ZIP i båda Plugin-arkiven | PASS |
| PlantUML JAR SHA-256, Java-rendering från extraherad Engine | PASS |
| TypeScript-parser 5.9.3 för sex genererade OpenCode-verktyg | PASS |

Inga domäninstruktioner, kunskapsfiler eller bokprojektmallar har ändrats. Resurslistor har gjorts explicita utan ändrat urval. Den historiska runtime-paritetsvalideraren behålls för spårbarhet men ersätts i CI av modulär arkivkontroll och current delivery-valideraren. Historiska rapporter behålls oförändrade.

Kvarstår: GitHub Actions på migrationsgrenen, verklig användning i respektive värd, EPUB-läsarbeteende och heltäckande end-to-end-publicering. Lokala regressionsprov och tillgängliga Pandoc/XeLaTeX är inte bevis på fullständig funktionell värdparitet.
