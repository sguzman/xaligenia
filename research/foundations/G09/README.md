# G09 — Rights and provenance audit (initial gate)

2026-12-12. All 32 G02 sources triaged; seven provider-policy families investigated, covering 12 source IDs. No item-level reproduction or commercial clearance granted by this audit. Remaining sources retain unknown terms; four also have unresolved access. No archival content acquired, no permissions requested, no fees paid. This is operational policy, not legal advice or a legal opinion. Recheck current terms at acquisition and publication.

## Provider findings
### P01 — FamilySearch

Sources: S-000014. Status: restricted_project_use. Default terms limit site materials to personal noncommercial use, with other uses requiring permission. Do not extract records for this public/commercial project without written clearance or locate independent custodian records.

Evidence level: indexed policy text. [Policy](https://www.familysearch.org/en/legal/terms) · [Policy](https://articles.familysearch.org/hc/en-us/articles/41672056350235-Do-I-have-a-legal-right-to-use-images-I-find-on-FamilySearch).

Next: Seek independent parish/archive sources first; do not scrape or use FamilySearch-derived data as a workaround.

### P02 — AGN

Sources: S-000015, S-000016, S-000017. Status: publication_permission_review. AGN describes a publication authorization procedure; March 2026 administrative simplification provides for updates to procedures. Do not assume older forms or requirements remain current.

Evidence level: indexed guidance and March 2026 agreement page inspected. [Policy](https://www.gob.mx/agn/acciones-y-programas/pasos-para-publicar-contenido-del-patrimonio-documental-resguardado-por-el-agn-398427) · [Policy](https://www.gob.mx/agn/acciones-y-programas/servicios-de-acceso-consulta-y-uso-del-patrimonio-documental) · [Policy](https://sidof.segob.gob.mx/notas/docFuente/5782079) · [Policy](https://sidof.segob.gob.mx/notas/docFuente/5795045).

Next: Consult accessible records under applicable access terms; check current item-specific use procedures before public reproduction.

### P03 — PARES

Sources: S-000018, S-000019, S-000020. Status: conditional_reuse_candidate. Indexed PARES guidance permits reproduction and use of descriptive information and public-domain state archive images with source attribution; other items may have restrictions or fees.

Evidence level: indexed policy text; direct FAQ retrieval failed. [Policy](https://pares.cultura.gob.es/pares/preguntas-frecuentes.html) · [Policy](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/678242) · [Policy](https://pares.cultura.gob.es/comunes/aviso-legal.html).

Next: Check each target record's own conditions and public-domain status; retain Ministry, archive, signature, URL and any additional conditions. Do not assume cited example record grants rights to target records.

### P04 — Digital Florentine Codex

Sources: S-000021. Status: component_specific_restrictions. Indexed permissions specify CC BY-NC-ND 4.0 for digitized manuscript images. Separate permissions cover transcriptions and translations; not automatically open. Site-specific permissions override any assumption from Getty Open Content.

Evidence level: indexed permissions; direct page returned cookie notice instead of content. [Policy](https://florentinecodex.getty.edu/about/3_Citations_and_Permissions) · [Policy](https://www.getty.edu/projects/florentine-codex/).

Next: Consult for research; link by folio and edition. No image or modern translation redistribution without separate review; use independently authored summaries where permissible.

### P05 — Real Biblioteca del Escorial

Sources: S-000022. Status: component_specific_restrictions. Indexed terms describe limited image use and special permissions for high quality and extensive reproduction; scientific publication terms may distinguish interior from cover.

Evidence level: indexed terms; direct authorized-use page retrieval failed. [Policy](https://rbme.patrimonionacional.es/s/rbme/page/t-rminos-de-uso) · [Policy](https://rbme.patrimonionacional.es/s/rbme/page/usos-autorizados-de-las-im-genes) · [Policy](https://rbme.patrimonionacional.es/s/rbme/page/informaci-n).

Next: Link manuscript, verify specific use, extent, edition and publication requirements; no image imports.

### P06 — INEGI

Sources: S-000026, S-000032. Status: conditional_reuse_candidate. General free-use terms allow commercial use as input to products, attribution, metadata preservation, disclosure of transformations and no implied endorsement. Specific historical scans or third-party publications may differ.

Evidence level: indexed official terms; specific items not checked. [Policy](https://www.inegi.org.mx/inegi/terminos.html).

Next: Verify actual table/file terms, attribution, date and provenance; preserve metadata; retain independent INEGI terms rather than asserting MIT on imported data.

### P07 — SlaveVoyages

Sources: S-000027. Status: component_specific_restrictions. Legacy legal page distinguishes historical documentary data described as public domain from imputed data licensed CC BY-NC 3.0 US. Other materials have distinct permissions, including software under GPL and images by custodians.

Evidence level: legal page inspected; current download/field terms not checked. [Policy](https://legacy.slavevoyages.org/blog/legal).

Next: Validate current release terms and field-level codebook; exclude imputed fields, estimates and restricted materials from unrestricted or commercial reuse unless separately cleared.

## Triage totals
- item_terms_unverified: 16
- unresolved_access: 4
- restricted_project_use: 1
- publication_permission_review: 3
- conditional_reuse_candidate: 5
- component_specific_restrictions: 3

The ledger records provider-level guidance, not rights ownership or item licensing. In particular, public-domain underlying historical works may coexist with restricted scans, edited text, modern translations, contractual access limits, cultural heritage requirements or third-party rights. Public availability alone is not clearance.

## Acquisition and release gates
1. Discovery: record a citation, URL, date, access status, source ID and original brief metadata. No restricted downloads or bulk extraction. This is the only affirmative baseline in the initial ledger.
2. Consultation: inspect applicable provider conditions and item metadata. Do not use FamilySearch materials for this project without explicit clearance; independent original custodians or other collections are alternatives. No credentials bypass, payments or outreach authorized.
3. Evidence: link page, folio or archive signature to each observation. Distinguish original factual paraphrase, quoted expression, transcription, translation, scan, and imputed/derived data. Assess source context, permission, applicable limitations, privacy and provenance separately. A citation is not a permission grant.
4. Public Git: publish original project notes and methods under MIT; third-party material only when specifically permitted and separately marked, with exact terms and notices. Do not put material into Git even temporarily when its redistribution is unclear. Do not upload restricted originals to external tools. Prefer links and original factual synthesis over third-party copies.
5. Books: use PCL for original book expression only. Imported content requires commercial-publication rights or an applicable statutory basis evaluated separately, in each edition, language, territory and format. Record permissions, attribution and restrictions; exclude noncommercial-only assets or get additional permission. Human signoff and jurisdiction-specific legal review before sale. Public-domain status is jurisdiction-specific; do not assume an old source is universally unrestricted.
6. Privacy and cultural context: do not acquire recent personal data, identify living private persons, or publish sensitive locations or restricted community knowledge. Distinguish historical public records from present-day personal information; consult community-specific protocols where relevant. Record archive and cultural restrictions rather than silently reclassifying them as copyright.

## Completion boundary
G09 establishes the initial triage and repeatable gates. Item-by-item permissions remain open until the relevant campaign selects actual records; no source is cleared by a provider-level policy alone. Legal guidance and publication permissions need recheck later. G03 may start with openly accessible demographic source candidates; when terms or access remain unclear, record a gap, use alternatives, or defer extraction without inventing data.
