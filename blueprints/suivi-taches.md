# Blueprint — Suivi des Tâches & Relances

**Goal:** Chaque matin, faire le point sur les tâches ouvertes, les leads à relancer et les demandes répétitives — puis proposer les prochaines actions. L'agent propose, Ezzouhir valide.

**Quand utiliser ce Blueprint:**
Déclencheurs : "point tâches", "suivi tâches", "qu'est-ce qui traîne ?", "on en est où ?" — ou la routine cloud `suivi-taches` (lun–ven 08h10 Casablanca).

**Exécuteur :** sous-agent `.claude/agents/sous-agent-taches.md`
**Route MCP :** Zapier (Google Sheets — lecture seule). Aucune écriture externe.

---

## Seuils

| Paramètre | Valeur |
|-----------|--------|
| Tâche qui stagne | Aucun mouvement depuis > 7 jours |
| Lead à relancer | Last Contact / Next Step Date dépassé de > 7 jours |
| Demande répétitive | ≥ 2 occurrences dans l'historique |

Modifier ici si les seuils changent — l'agent lit ce tableau.

---

## Inputs

| Input | Source | Obligatoire |
|-------|--------|-------------|
| Tâches ouvertes | `live/tasks.md` | Oui |
| Contexte & blocages | `live/state.md`, `intel/focus.md` | Oui |
| Pipeline CRM | Sheet "Leads & Pipeline (Sample)" via Zapier | Non — section sautée si Zapier indisponible |
| Historique des demandes | `.wolf/memory.md`, `decisions/ledger.md` | Non |
| Skills existants | `.claude/skills/`, `blueprints/` | Oui (pour ne pas proposer un doublon) |

---

## Séquence

**Étape 1 — Suivi des to-do**
Lire `live/tasks.md`. Pour chaque `- [ ]` :
- 🔴 **En retard** : `Due` < date du jour, ou blocage explicite (dépend d'un autre point non fait)
- 🟡 **Stagne** : aucune mention / mise à jour depuis > 7 jours (dernière date visible dans le fichier, `state.md` ou git log)
- 🟢 **OK** : le reste
Croiser avec `intel/focus.md` pour pondérer par priorité.

**Étape 2 — CRM & leads** *(sauter le lundi — `pipeline-recap` couvre déjà)*
Via `execute_zapier_read_action` : lire toutes les lignes du sheet.
Exclure les étapes Won / Lost.
Garder les leads dont la date de dernier contact (ou Next Step Date) est dépassée de > 7 jours.
Pour chacun : 1 phrase de contexte + angle de relance proposé.
Si Zapier échoue → noter "CRM non lu : [raison]" et continuer. **Ne pas relancer l'appel.**

**Étape 3 — Détection des répétitions**
Parcourir `.wolf/memory.md` (et `decisions/ledger.md`) : regrouper les actions/demandes similaires.
Si un groupe ≥ 2 occurrences ET aucun skill/blueprint existant ne le couvre → candidat skill.
Pour chaque candidat : nom proposé, déclencheur, ce que ça automatiserait.

**Étape 4 — Top 3 actions**
Choisir les 3 actions à plus fort impact (urgence × priorité focus.md). Formuler chacune en action concrète.

**Étape 5 — Rapport**
Sauvegarder dans `live/reviews/taches-YYYYMMDD.md` (format ci-dessous).
Retourner le résumé à l'appelant.

---

## Format du Rapport

```markdown
# Point Tâches — YYYY-MM-DD

## Top 3 actions du jour
1. ...
2. ...
3. ...

## To-do
| Statut | Tâche | Échéance | Pourquoi |
|--------|-------|----------|----------|

## Leads à relancer
| Entreprise | Contact | Étape | Dernier contact | Angle de relance |
|------------|---------|-------|-----------------|------------------|

## Skills candidats
| Demande répétée | Occurrences | Skill proposé | Déclencheur |
|-----------------|-------------|---------------|-------------|

## Validations attendues
- [ ] Relancer [lead] → lancer `lead-update-followup` ?
- [ ] Créer le skill [nom] ?
```

---

## Garde-fous

- **Lecture seule** : ne modifie ni `live/tasks.md`, ni le CRM, ni Gmail. Seul fichier écrit : le rapport.
- Relances → proposées, puis exécutées par `lead-update-followup` **après validation**.
- Nouveau skill → proposé, puis créé **après validation** (règle permissions.md).
- Rien n'est envoyé.

---

## Après exécution

Après validation des actions par Ezzouhir : mettre à jour `live/tasks.md` (cocher / ajouter) et logger dans `.wolf/memory.md`.
