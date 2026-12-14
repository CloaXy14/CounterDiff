# RivalDiff — Documentation Française (HETIC 2026)

## English Summary

**RivalDiff** is a deterministic-first competitor positioning and pricing watchdog built for the **AI Agents for Founders Challenge — HETIC 2026** (Devpost).

- **Live Demo (€0.00):** https://rivaldiff-alpha.vercel.app (FastAPI backend on Render Frankfurt: `https://rivaldiff.onrender.com`)
- **Core Idea:** Stages 1–2 extract public B2B pages, redact personal contact data, filter boilerplate/noise, and score diffs in deterministic Python at **0 LLM tokens** (short-circuiting at zero tokens when no material change occurs). Only material chunks reach free-tier/open-weight models (`Groq` → `Google AI Studio` → `OpenRouter :free` → local `Ollama`), and execution strictly stops at a server-enforced **Strategic Stance Gate** (`HTTP 409 Conflict` if bypassed) before any battlecard or copy draft is synthesized.
- **English Documentation:** [`README.md`](../../README.md) · [`docs/judge-quickstart.md`](../judge-quickstart.md) · [`docs/ai-disclosure.md`](../ai-disclosure.md) · [`docs/human-judgment.md`](../human-judgment.md) · [`docs/responsible-ai.md`](../responsible-ai.md) · [`docs/devpost-page.md`](../devpost-page.md)

---

## 1. Présentation

**Savoir ce que vos concurrents ont changé. Décider ce que cela signifie. 0,00 € par exécution.**

Les fondateurs et responsables marketing perdent plusieurs heures chaque semaine à vérifier manuellement les pages tarifaires et les messages de leurs concurrents. Les signaux importants (hausse par siège, suppression d'un plan gratuit, nouvelle fonctionnalité clé) se noient dans le bruit HTML, tandis qu'une simple bannière promotionnelle ou un test A/B déclenche souvent une réaction précipitée.

RivalDiff automatise la détection factuelle sans retirer la décision stratégique au fondateur :

1. **Collecte publique et nettoyage (`0` token) :** respecte `robots.txt` (RFC 9309), vérifie les redirections contre le SSRF, supprime les menus/pieds de page et masque toute coordonnée personnelle avant stockage.
2. **Diff structurel filtré (`0` token) :** ignore les années de copyright, horodatages, bandeaux cookies, jetons CSRF et paramètres UTM. Si aucun bloc ne dépasse le seuil de matérialité (`0.45`), l'analyse s'arrête immédiatement à **0 token LLM**.
3. **Classification sourcée (Appel LLM #1, gratuit) :** seuls les blocs modifiés sont envoyés au routeur gratuit. Chaque signal inclut des citations exactes vérifiées mot pour mot par le code et un encadré obligatoire **« Pourquoi vous pourriez ignorer ce signal »** (*counter-interpretation*).
4. **Porte de Décision Stratégique (`HTTP 409`, `0` token) :** le serveur bloque toute synthèse tant que le fondateur n'a pas enregistré son avis initial à l'aveugle, examiné le signal face au contre-argument, choisi une posture (`Ignore`, `Match`, `Counter-Position`, `Double Down on Differentiator`) et saisi sa propre justification en une phrase.
5. **Synthèse et journal d'audit chaîné (Appel LLM #2 ou modèle déterministe à `0` token) :** génère des fiches argumentaires (*battlecards*) et suggestions de titres conditionnées par la posture humaine. Chaque brouillon conserve le statut `DRAFT` jusqu'à validation individuelle, avec export JSON/Markdown vérifiable par chaîne de hachage SHA-256.

---

## 2. Tester RivalDiff en 60 secondes (0,00 €)

1. Ouvrez **https://rivaldiff-alpha.vercel.app** (ou lancez en local avec `docker compose up --build` puis ouvrez `http://localhost:5173`).
   - Si le serveur gratuit Render redémarre (~45 s de mise en veille), attendez la bannière de disponibilité ou cochez **Run in Cached Replay mode**.
2. Cliquez sur **`▶ S1` (`Pricing tier overhaul`)** pour comparer le produit fictif **Tallyflow** (`49 €/mois` forfait agence) face à **Checkwise**.
3. À la **Porte de Décision Stratégique** (`/run/<id>/gate`) :
   - saisissez votre intuition à l'aveugle avant l'affichage de l'IA (`1`, `2` ou `3`) ;
   - comparez l'analyse IA et la carte ambre « Pourquoi vous pourriez ignorer ce signal » ;
   - testez **Generate** avant d'avoir décidé tous les signaux : l'API renvoie **`HTTP 409 Conflict`** ;
   - sélectionnez un verdict, une posture stratégique et rédigez une phrase de justification originale par signal.
4. Validez, éditez ou rejetez les brouillons un par un sur `/run/<id>/outputs`, puis téléchargez `audit.json` et vérifiez la chaîne avec :
   ```bash
   python3 scripts/verify_audit.py path/to/audit.json
   ```
5. Cliquez sur **`▶ S3` (`Noisy non-material change`)** pour vérifier l'arrêt déterministe à **0 token dépensé**.

### Les 4 modes d'exécution sans coût

- **Démo hébergée 1-clic (`S1`–`S3`) :** aucune inscription, aucune carte bancaire.
- **Clé gratuite personnelle (BYOK) :** Groq, Google AI Studio ou OpenRouter `:free`, conservée uniquement en mémoire vive du navigateur (jamais en `localStorage`, cookie ou log serveur).
- **Mode Cached Replay & repli déterministe :** utilise les enregistrements Call #1 vérifiés + synthétiseur Jinja2 (`0` token) si les quotas partagés sont épuisés.
- **Ollama en local (`qwen3:8b`) :** `docker compose --profile ollama up --build` avec `OLLAMA_BASE_URL=http://ollama:11434` pour qu'aucun texte ne quitte la machine.

---

## 3. Architecture Technique

![Architecture RivalDiff](../architecture.png)

Source Mermaid vérifiée sur le code : [`docs/architecture.mmd`](../architecture.mmd) (exportable via `make diagram`).

---

## 4. Conformité HETIC 2026 et IA Responsable

| Exigence HETIC 2026 | Implémentation RivalDiff | Référence |
|---|---|---|
| **Equal Access AI (0,00 €)** | Modèles gratuits / open-weight uniquement ; blocage au démarrage de tout endpoint payant | [`docs/ai-disclosure.md`](../ai-disclosure.md) |
| **Checkpoint humain obligatoire** | Pause serveur `AWAITING_HUMAN_REVIEW` (`HTTP 409`), intuition à l'aveugle, contre-interprétations | [`docs/human-judgment.md`](../human-judgment.md) |
| **RGPD & `robots.txt` (France/UE)** | Pages B2B publiques uniquement, `RivalDiffBot/1.0` (RFC 9309), blocage SSRF, masquage PII avant stockage | [`docs/responsible-ai.md`](../responsible-ai.md), [`README.md#crawling-policy`](../../README.md#crawling-policy) |
| **Zéro secret & transparence** | `.env.example` vide, `gitleaks` en CI, journalisation filtrée, licences tierces déclarées | [`THIRD_PARTY.md`](../../THIRD_PARTY.md) |

---

## 5. Index des Documents & Équipe

- **Installation & politique de crawl complète :** [`README.md`](../../README.md)
- **Guide rapide jury (60 s) :** [`docs/judge-quickstart.md`](../judge-quickstart.md)
- **Déclaration IA (modèles & outils de développement) :** [`docs/ai-disclosure.md`](../ai-disclosure.md)
- **Jugement humain par conception :** [`docs/human-judgment.md`](../human-judgment.md)
- **IA responsable, RGPD et limites :** [`docs/responsible-ai.md`](../responsible-ai.md)
- **Protocole de mesure temps gagné :** [`docs/benchmark/protocol.md`](../benchmark/protocol.md)
- **Page Devpost & script vidéo :** [`docs/devpost-page.md`](../devpost-page.md) · [`docs/demo-video-script.md`](../demo-video-script.md)

**Équipe :** 2 à 4 étudiants de l'enseignement supérieur (HETIC Paris, 18+), code et documentation produits entre le 16 novembre et le 18 décembre 2026 sous licence MIT ([`LICENSE`](../../LICENSE)).
