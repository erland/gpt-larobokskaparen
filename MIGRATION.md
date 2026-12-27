# Migrering till GPT Byggaren 1.7.1

Originalinstruktionen i `gpt-configuration/instructions.md`, gemensam kärna, fyra kanoniska Skills, kunskapsfiler och bokprojektmallar bevaras. Projektets föregående release är 1.3.6; 1.4.0 föreslås för den nya distributionen.

Den officiella byggmotorn 1.7.1 har installerats i en separat kopia. Sex aktiva runtime-mål (Custom GPT fortsatt avstängt), Claude Plugin med genererad `/larobokskaparen:start`, explicit resursägarskap (samma resursurval) och separat bokmotor. PlantUML är fortsatt versions- och hashlåst. Den hämtade, verifierade JAR-filen ingår i projekt-ZIP och Engine ZIP för lokal reproducerbarhet; den hämtas på nytt vid CI och checkas inte in i Git.

Se `MIGRATION-VALIDATION.md` för aktuell evidens. Tidigare acceptans- och releaserapporter behålls som historik. Ingen funktionell värdparitet antas.
