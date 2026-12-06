# Kitsune Wisp — site

Site vitrine statique du studio Kitsune Wisp (kitsunewisp.com) : présentation d'Engawa, confidentialité, mentions légales.

Propriétaire, tous droits réservés : voir `LICENSE`.

## Contenu

- `site/` : HTML/CSS statique, sans script ni ressource tierce (FR à la racine, EN sous `en/`).
- Identité : « Origami nocturne », source `docs/brand/kitsune-wisp/` dans le dépôt Engawa.
- Déploiement : `.github/workflows/pages.yml` publie `site/` sur GitHub Pages à chaque push sur `main`.
- Tests : `uv run pytest` (pages obligatoires, liens internes, aucune dépendance tierce).
- Aperçu local : `python3 -m http.server -d site 8000`.
