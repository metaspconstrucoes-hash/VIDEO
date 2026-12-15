# 12 — Rights, licences and ethics (non-negotiable)

Not legal advice — when in doubt, the owner asks a lawyer. But the agent never ships a known violation.

## 1. Every asset has a paper trail

`projects/<slug>/credits.md` lists, per asset: what, source URL/vendor, author, licence, licence URL,
attribution text, date obtained, restrictions (e.g. "no paid ads", "editorial only").

## 2. Licence cheat-sheet

| Licence | Commercial ad use | Notes |
| --- | --- | --- |
| Public domain / CC0 | Yes | Still check trademarks/likeness in the content |
| CC BY | Yes, with attribution | Put attribution in description/credits |
| CC BY-SA | Yes, but derivatives must be shared alike | Risky for ads — avoid |
| CC BY-NC (any NC) | **No** | Non-commercial only |
| CC BY-ND | Only unmodified | Editing = modification |
| Royalty-free library | Usually yes | Read tier: some exclude paid ads, broadcast, or templates |
| "Free to use" with no licence | **No** until proven | No licence = all rights reserved |

Openverse results carry the licence per item — keep it with the file (`tools/openverse_sfx.py` writes it).

## 3. Music

Commercial songs need a sync licence (composition) AND a master licence (recording). Platform "commercial
sound libraries" are for organic posts; paid ads need cleared music. AI music: check the model's terms for
commercial use and ownership.

## 4. People

- Image rights (Brazil: direito de imagem, Constitution art. 5 X and Civil Code art. 20): written release
  (autorização de uso de imagem) for every identifiable person, specifying media, territory and term.
- Minors: release signed by parents/guardians.
- Voice clones and AI likenesses of real people: explicit written consent. Never impersonate a real person.
- LGPD: personal data from clients/leads stays out of the repo.

## 5. Advertising rules

- Brazil: CONAR (Código Brasileiro de Autorregulamentação Publicitária) and the Consumer Defence Code
  (CDC — art. 36–38: advertising must be identifiable as such, no misleading or abusive claims; the
  advertiser must hold the data that substantiate claims). Real estate ads: show CRECI/registration where
  required, the project's registration (memorial de incorporação) for off-plan sales, and don't present
  renders as finished reality without saying "imagem ilustrativa".
- Influencer/UGC: disclose paid partnerships (#publi / "publicidade").
- Platform ad policies: before/after, health, finance and housing ads have special rules (e.g. Meta's special
  ad category for housing restricts targeting).

## 6. Software & assets licences inside this repo

OpenMontage AGPL-3.0 (if we modify it and offer it as a network service, source must be offered) ·
Remotion: company licence needed above 3 employees · HyperFrames Apache-2.0 · Clipwing skills: no licence
file (private use) · MotionVideo Pro prompts: never stored or redistributed · fonts: check each font's licence.
