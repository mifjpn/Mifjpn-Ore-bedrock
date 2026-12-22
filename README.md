# Mifjpn Ore-UI Theme & 128x Glowing Ores PBR — Bedrock Edition

![Bedrock](https://img.shields.io/badge/Bedrock_%26_Pocket-26.0%2B-0078D4?style=flat-square)
![Engine](https://img.shields.io/badge/min__engine__version-1.26.0-1f6feb?style=flat-square)
![OreUI](https://img.shields.io/badge/Ore_UI-Server_Form_Safe_9_Slice_%26_Palette-10b981?style=flat-square)
![Pipeline](https://img.shields.io/badge/RenderDragon-128x_Faceted_Ore_PBR-8957e5?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-2ea043?style=flat-square)

Procedural **Server-Form-Safe Colorful Dark-Slate Ore-UI Theme & 23 Faceted 128x128 Emissive/Metallic Ore Block PBR Sets (`Mifjpn-Ore-Bedrock.mcpack`)** engineered from scratch for **Minecraft Bedrock & Pocket Edition 26.0+** (`min_engine_version: 1.26.0`, RenderDragon / Vibrant Visuals).

外部画像や第三者 UI アセットを使用せず、**カスタムサーバーフォーム（Geyser / CommandPanels 等）や Pocket Edition タッチ操作と競合しない `ui/_global_variables.json` カラーパレット＆ 9スライス立体ベベル UI パーツ** と、**通常石・深層岩・ネザー鉱石18種＋原石ブロック3種＋古代の残骸の 128x128 多面結晶・金属反射・微発光 PBR** を `NumPy` + `Pillow` から自動合成するパック（MITライセンス）です。

---

## Key Features / 技術仕様

* **Form-Safe Colorful Dark-Slate Ore-UI Styling (`ui/_global_variables.json` + `textures/ui/*`)**
  * Styles typography, emerald/cobalt beveled buttons (`button_borderless_light*`, `button_borderless_dark*`), dark-obsidian dialog backgrounds (`dialog_background_opaque`), HUD tip banners, and amethyst-cyan tooltip frames (`purpleBorder`) via clean 9-slice metadata without overriding screen layout JSONs.
* **23 Crystalline & Metallic 128x128 Ore Block PBR Sets (`textures/blocks/*_ore`, `raw_*_block`, `ancient_debris_*`)**
  * Octagonal faceted gemstone normals (`_normal`), high metallic luster on gold/iron/copper veins (`M=234..248, R=26..50`), and subtle cave-visibility luminescence (`E=54..198`) on diamond, emerald, redstone, lapis, quartz, and gold deposits.

---

## License

MIT License