# Adaptateurs d'agents et d'environnements

## Principe

Le contrat commun reste dans `AGENTS.md`. Les fichiers spécifiques à un agent sont des points d'entrée minces qui indiquent où trouver le contrat et le profil actif. Les règles ne sont pas copiées dans chaque fichier fournisseur : cela évite les divergences.

## Adaptateurs présents

| Agent / environnement | Point d'entrée | Rôle |
|---|---|---|
| Claude Code | `CLAUDE.md` | Renvoie au contrat commun et au profil actif |
| ChatGPT / agents conversationnels | `CHATGPT.md` | Rappelle la mémoire Git et la validation humaine |
| GitHub Copilot | `.github/copilot-instructions.md` | Renvoie aux règles communes pour les tâches GitHub |
| Agents compatibles AGENTS.md | `AGENTS.md` | Contrat principal et lien vers le profil actif |

## Contrat d'un nouvel adaptateur

Un adaptateur spécifique doit :
1. indiquer le fichier de règles commun à lire ;
2. pointer vers `docs/PROJECT-PROFILE.md` si présent ;
3. respecter les instructions locales de sous-dossiers ;
4. ne pas dupliquer le contenu normatif ;
5. décrire uniquement les particularités réelles de l'agent ou de l'environnement ;
6. rester sans secret, sans privilège implicite et sans action automatique externe.

Ajouter un nouvel adaptateur seulement si l'environnement possède un mécanisme d'instructions distinct et documenté. Ne pas générer une multitude de fichiers vides pour des agents non utilisés.

## Environnements et outils

Les profils décrivent les exigences métier/techniques. Les environnements d'exécution (macOS, Linux, Windows, conteneur, CI, simulateur, appareil physique, banc de test) sont des dimensions complémentaires à déclarer dans les spécifications et la stratégie de tests. Un profil ne doit pas imposer Docker ou une toolchain sans justification.
