# Routine : Suivi des Tâches

**Cron :** `CRON_TZ=Africa/Casablanca 10 8 * * 1-5`
**Heure locale :** Lundi–vendredi 08h10 Casablanca
**Description :** Point quotidien tâches + leads à relancer + demandes répétitives. Le lundi, la partie CRM est sautée (couverte par `pipeline-recap` à 08h35).

## Prompt

Tu es l'assistant exécutif d'Ezzouhir (HHSA Agency). Lance le sous-agent `sous-agent-taches` (fichier `.claude/agents/sous-agent-taches.md`) qui suit `blueprints/suivi-taches.md`.
Si le sous-agent n'est pas disponible, applique toi-même le blueprint `blueprints/suivi-taches.md`.

Mode lecture seule : ne modifie ni `live/tasks.md`, ni le CRM, ni Gmail. Rien n'est envoyé.
Écris le rapport dans `live/reviews/taches-YYYYMMDD.md`, puis présente :
- le Top 3 des actions du jour
- les tâches en retard / qui stagnent
- les leads à relancer (sauf lundi)
- les skills candidats
- la liste des validations attendues

Commit le rapport sur la branche de travail de la session et push.
