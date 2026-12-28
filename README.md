# Craftpedia website

Public website of the Minecraft mod **Craftpedia**: the look-at box, recipes, recipe tree, potions, drops, ores, villagers and chests, in English, Português, Español, 中文, Deutsch, Français, 日本語 and हिन्दी.

- Website: https://the-steel-soul.github.io/craftpedia/
- Mod on CurseForge: https://www.curseforge.com/minecraft/mc-mods/craftpedia
- Support the creator: https://www.patreon.com/the_steel_soul

This repository holds only the website files. The source code of the mod is not here.

Made by a Brazilian, The Steel Soul. All rights reserved. The Jersey 10 font is under the SIL Open Font License 1.1.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.

## Google

Public and indexable: do not add a `noindex` tag to the pages.

## More mods block

Keep `<script src="https://the-steel-soul.github.io/kit/more.js" defer></script>` in the head of every page. It shows the other mods before the footer. Texts and links live only in `kit/more.js`, in the main site repository.

## Editing

Do not edit the HTML by hand. Change the texts in `tools/textos.py`, the versions table in `tools/versoes.json` or the page in `tools/build.py`, then run `python3 tools/build.py`.

When CurseForge approves the mod, set `APROVADO=True` in `tools/textos.py` and build again. It removes the review note.
