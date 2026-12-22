from pathlib import Path
import numpy as np
from PIL import Image

from ore_solver import fbm_2d, height_to_normal_dx, save_pbr_triplet, write_json_nobom

Resample = getattr(Image, "Resampling", Image)

HOST_MATRICES = {
    "stone":      ((0.47, 0.48, 0.50), (0.36, 0.37, 0.39), 184),
    "deepslate":  ((0.27, 0.28, 0.31), (0.18, 0.19, 0.22), 172),
    "netherrack": ((0.44, 0.18, 0.18), (0.29, 0.11, 0.11), 196),
}

ORE_BLOCK_SPECS = [
    ("coal_ore",               "stone",      (0.14, 0.14, 0.16), (0.07, 0.07, 0.09),  20,   0,  92, 1.3, 101),
    ("deepslate_coal_ore",     "deepslate",  (0.13, 0.13, 0.15), (0.06, 0.06, 0.08),  20,   0,  88, 1.3, 113),
    ("copper_ore",             "stone",      (0.86, 0.48, 0.30), (0.30, 0.62, 0.50), 236,  24,  44, 1.5, 127),
    ("deepslate_copper_ore",   "deepslate",  (0.88, 0.50, 0.32), (0.28, 0.64, 0.52), 238,  28,  42, 1.5, 139),
    ("iron_ore",               "stone",      (0.86, 0.74, 0.62), (0.58, 0.46, 0.38), 234,  20,  50, 1.4, 151),
    ("deepslate_iron_ore",     "deepslate",  (0.88, 0.76, 0.64), (0.60, 0.48, 0.40), 236,  24,  48, 1.4, 163),
    ("gold_ore",               "stone",      (1.00, 0.84, 0.24), (0.82, 0.56, 0.12), 248,  54,  26, 1.6, 179),
    ("deepslate_gold_ore",     "deepslate",  (1.00, 0.86, 0.26), (0.84, 0.58, 0.14), 248,  60,  26, 1.6, 191),
    ("nether_gold_ore",        "netherrack", (1.00, 0.84, 0.22), (0.84, 0.54, 0.12), 248,  64,  28, 1.6, 211),
    ("redstone_ore",           "stone",      (1.00, 0.32, 0.26), (0.68, 0.06, 0.08),  35, 192,  28, 1.8, 223),
    ("deepslate_redstone_ore", "deepslate",  (1.00, 0.34, 0.28), (0.70, 0.08, 0.10),  35, 198,  26, 1.8, 239),
    ("emerald_ore",            "stone",      (0.32, 0.98, 0.54), (0.06, 0.62, 0.28),  25, 156,  18, 2.2, 251),
    ("deepslate_emerald_ore",  "deepslate",  (0.34, 1.00, 0.56), (0.08, 0.64, 0.30),  25, 164,  18, 2.2, 269),
    ("lapis_ore",              "stone",      (0.28, 0.50, 0.96), (0.12, 0.24, 0.66),  45,  88,  34, 1.5, 283),
    ("deepslate_lapis_ore",    "deepslate",  (0.30, 0.52, 0.98), (0.14, 0.26, 0.68),  45,  94,  34, 1.5, 293),
    ("diamond_ore",            "stone",      (0.58, 0.98, 1.00), (0.16, 0.74, 0.86),  30, 174,  14, 2.3, 307),
    ("deepslate_diamond_ore",  "deepslate",  (0.62, 0.99, 1.00), (0.18, 0.76, 0.88),  30, 182,  14, 2.3, 317),
    ("quartz_ore",             "netherrack", (0.96, 0.93, 0.88), (0.78, 0.72, 0.66),  15,  72,  24, 2.0, 331),
]

RAW_AND_DEBRIS_SPECS = [
    ("raw_iron_block",      (0.84, 0.71, 0.58), (0.52, 0.40, 0.32), 228,  18, 56, 401),
    ("raw_copper_block",    (0.86, 0.48, 0.30), (0.30, 0.62, 0.50), 232,  22, 52, 419),
    ("raw_gold_block",      (1.00, 0.83, 0.22), (0.78, 0.50, 0.10), 246,  52, 32, 433),
    ("ancient_debris_side", (0.40, 0.30, 0.27), (0.22, 0.16, 0.15), 196,  34, 78, 449),
    ("ancient_debris_top",  (0.44, 0.33, 0.30), (0.24, 0.17, 0.16), 204,  40, 72, 463),
]


def build_colorful_oreui_theme(pack_root: Path):
    write_json_nobom(pack_root / "ui" / "_global_variables.json", {
        "$title_text_color": [0.96, 0.98, 1.0],
        "$main_header_text_color": [0.38, 0.95, 0.72],
        "$sub_header_text_color": [0.56, 0.84, 0.98],
        "$pocket_title_text_color": [0.38, 0.95, 0.72],
        "$body_text_color": [0.90, 0.93, 0.97],
        "$dark_body_text_color": [0.20, 0.24, 0.30],
        "$light_button_default_text_color": [0.96, 0.98, 1.0],
        "$light_button_hover_text_color": [1.0, 0.96, 0.72],
        "$light_button_pressed_text_color": [0.58, 0.98, 0.78],
        "$dark_button_default_text_color": [0.92, 0.95, 0.99],
        "$dark_button_hover_text_color": [0.46, 0.94, 1.0],
        "$dark_button_pressed_text_color": [0.38, 0.95, 0.72],
        "$tab_unchecked_text_color": [0.72, 0.78, 0.86],
        "$tab_checked_text_color": [0.42, 0.96, 0.74],
        "$item_stack_count_color": [1.0, 0.98, 0.92],
        "$experience_text_color": [0.36, 0.98, 0.62],
        "$tool_tip_text": [0.95, 0.97, 1.0]
    })

    ui_tex_dir = pack_root / "textures" / "ui"
    ui_tex_dir.mkdir(parents=True, exist_ok=True)

    def _write_bevel_9slice(stem: str, fill_rgb, top_hi_rgb, bot_sh_rgb, border_rgb, alpha_val: int = 255, sz: int = 32, slice_px: int = 6):
        img = np.zeros((sz, sz, 4), dtype=np.uint8)
        yy, xx = np.meshgrid(np.arange(sz), np.arange(sz), indexing="ij")

        grad = 1.06 - 0.12 * (yy.astype(np.float32) / max(sz - 1, 1))
        body = np.clip(np.array(fill_rgb, np.float32)[None, None, :] * grad[..., None], 0.0, 1.0)

        is_outer = (xx < 2) | (xx >= sz - 2) | (yy < 2) | (yy >= sz - 2)
        is_top_bevel = (~is_outer) & ((yy < 4) | (xx < 4))
        is_bot_bevel = (~is_outer) & ((yy >= sz - 5) | (xx >= sz - 4))

        rgb = body.copy()
        rgb = np.where(is_top_bevel[..., None], np.array(top_hi_rgb, np.float32), rgb)
        rgb = np.where(is_bot_bevel[..., None], np.array(bot_sh_rgb, np.float32), rgb)
        rgb = np.where(is_outer[..., None], np.array(border_rgb, np.float32), rgb)

        corner_cut = ((xx == 0) | (xx == sz - 1)) & ((yy == 0) | (yy == sz - 1))
        img[..., :3] = np.clip(np.rint(rgb * 255.0), 0, 255).astype(np.uint8)
        img[..., 3] = np.where(corner_cut, 0, alpha_val).astype(np.uint8)

        Image.fromarray(img).save(ui_tex_dir / f"{stem}.png", format="PNG", compress_level=5)
        write_json_nobom(ui_tex_dir / f"{stem}.json", {
            "nineslice_size": slice_px,
            "base_size": [sz, sz]
        })

    _write_bevel_9slice("dialog_background_opaque",       (0.13, 0.15, 0.20), (0.24, 0.28, 0.36), (0.07, 0.08, 0.12), (0.04, 0.05, 0.08), 255)
    _write_bevel_9slice("purpleBorder",                   (0.09, 0.10, 0.16), (0.34, 0.86, 0.96), (0.46, 0.24, 0.78), (0.04, 0.05, 0.09), 236)
    _write_bevel_9slice("hud_tip_text_background",        (0.10, 0.12, 0.17), (0.28, 0.84, 0.64), (0.06, 0.08, 0.12), (0.03, 0.04, 0.07), 210)

    _write_bevel_9slice("button_borderless_light",        (0.22, 0.26, 0.34), (0.36, 0.42, 0.52), (0.12, 0.15, 0.21), (0.06, 0.07, 0.11), 255)
    _write_bevel_9slice("button_borderless_lighthover",   (0.18, 0.56, 0.40), (0.34, 0.88, 0.62), (0.10, 0.34, 0.24), (0.86, 0.98, 0.90), 255)
    _write_bevel_9slice("button_borderless_lightpressed", (0.13, 0.42, 0.30), (0.09, 0.28, 0.20), (0.24, 0.68, 0.48), (0.34, 0.88, 0.62), 255)

    _write_bevel_9slice("button_borderless_dark",         (0.15, 0.18, 0.24), (0.25, 0.30, 0.40), (0.08, 0.10, 0.15), (0.04, 0.05, 0.08), 255)
    _write_bevel_9slice("button_borderless_darkhover",    (0.16, 0.42, 0.68), (0.36, 0.76, 0.98), (0.09, 0.24, 0.44), (0.84, 0.96, 1.00), 255)
    _write_bevel_9slice("button_borderless_darkpressed",  (0.11, 0.30, 0.50), (0.07, 0.18, 0.32), (0.22, 0.54, 0.82), (0.36, 0.76, 0.98), 255)


def build_128x_crystalline_ores_pbr(pack_root: Path, res: int = 128):
    blocks_dir = pack_root / "textures" / "blocks"
    yy, xx = np.meshgrid(np.linspace(0.0, 1.0, res, endpoint=False, dtype=np.float32), np.linspace(0.0, 1.0, res, endpoint=False, dtype=np.float32), indexing="ij")

    host_cache = {}
    for m_key, (hi_c, lo_c, r_base) in HOST_MATRICES.items():
        if m_key == "deepslate":
            n_rock = fbm_2d(xx * 9.0, yy * 24.0, octaves=4, seed=501)
        elif m_key == "netherrack":
            n_rock = fbm_2d(xx * 18.0, yy * 18.0, octaves=4, seed=547)
        else:
            n_rock = fbm_2d(xx * 14.0, yy * 14.0, octaves=4, seed=593)
        col = np.array(lo_c, np.float32) * (1.0 - n_rock[..., None]) + np.array(hi_c, np.float32) * n_rock[..., None]
        host_cache[m_key] = (col, n_rock, r_base)

    cluster_pts = [
        (0.26, 0.28, 0.13), (0.68, 0.24, 0.11), (0.48, 0.48, 0.15),
        (0.24, 0.70, 0.12), (0.74, 0.66, 0.14), (0.52, 0.80, 0.10), (0.38, 0.20, 0.09)
    ]

    for stem, m_key, core_c, edge_c, mv, ev, rv, sharp, seed in ORE_BLOCK_SPECS:
        rock_col, n_rock, r_rock = host_cache[m_key]
        n_warp = fbm_2d(xx * 16.0, yy * 16.0, octaves=3, seed=seed)
        n_facet = np.abs(fbm_2d(xx * 28.0 + 1.4, yy * 28.0 + 2.2, octaves=3, seed=seed + 37) - 0.5) * 2.0

        vein_field = np.zeros((res, res), dtype=np.float32)
        rng = np.random.default_rng(seed)
        for px, py, rad in cluster_pts:
            jx = px + (rng.random() - 0.5) * 0.08
            jy = py + (rng.random() - 0.5) * 0.08
            dx = np.abs(xx - jx)
            dy = np.abs(yy - jy)
            d_oct = np.maximum(dx, dy) * 0.45 + np.sqrt(dx * dx + dy * dy) * 0.65
            vein_field = np.maximum(vein_field, np.clip(1.0 - (d_oct + (n_warp - 0.5) * 0.075) / rad, 0.0, 1.0))

        in_ore = vein_field > 0.18
        vt = np.clip((vein_field - 0.18) / 0.82, 0.0, 1.0)
        facet_hi = np.power(np.clip(vt * 0.75 + n_facet * 0.45, 0.0, 1.0), sharp)

        cc = np.array(core_c, np.float32)
        ec = np.array(edge_c, np.float32)
        ore_col = ec * (1.0 - facet_hi[..., None]) + cc * facet_hi[..., None]

        socket_ao = np.where((vein_field > 0.05) & (~in_ore), 0.76, 1.0)
        rgb = np.where(in_ore[..., None], np.clip(ore_col, 0.0, 1.0), np.clip(rock_col * socket_ao[..., None], 0.0, 1.0))

        h = np.where(in_ore, 0.60 + vt * 0.28 + n_facet * 0.10, 0.36 + n_rock * 0.16)
        m_out = np.where(in_ore, float(mv), 0.0)
        e_out = np.where(in_ore, float(ev) * (0.55 + 0.45 * facet_hi), 0.0)
        r_out = np.where(in_ore, float(rv) + (1.0 - facet_hi) * 20.0, float(r_rock))

        save_pbr_triplet(
            blocks_dir, stem,
            np.concatenate([np.clip(np.rint(rgb * 255.0), 0, 255).astype(np.uint8), np.full((res, res, 1), 255, dtype=np.uint8)], axis=-1),
            height_to_normal_dx(h, strength=4.2),
            np.stack([
                np.clip(np.rint(m_out), 0, 255).astype(np.uint8),
                np.clip(np.rint(e_out), 0, 255).astype(np.uint8),
                np.clip(np.rint(r_out), 0, 255).astype(np.uint8),
                np.full((res, res), 255, dtype=np.uint8)
            ], axis=-1)
        )

    for stem, hi_c, lo_c, mv, ev, rv, seed in RAW_AND_DEBRIS_SPECS:
        if "ancient_debris" in stem:
            scale_y = yy * (10.0 if "side" in stem else 14.0)
            n_deb = fbm_2d(xx * 14.0, scale_y, octaves=4, seed=seed)
            cracks = np.power(np.clip(1.0 - np.abs(n_deb - 0.5) * 4.2, 0.0, 1.0), 2.0)
            col = np.array(lo_c, np.float32) * (1.0 - n_deb[..., None]) + np.array(hi_c, np.float32) * (0.75 + 0.45 * n_deb[..., None])
            col = np.where((cracks > 0.55)[..., None], col + np.array([0.45, 0.18, 0.06], np.float32) * cracks[..., None], col)
            h = 0.48 + n_deb * 0.30 - cracks * 0.22
            m_out = np.full((res, res), float(mv), dtype=np.float32) * (1.0 - cracks * 0.5)
            e_out = np.where(cracks > 0.55, float(ev) * cracks * 2.4, 0.0)
            r_out = np.full((res, res), float(rv), dtype=np.float32) + (1.0 - n_deb) * 24.0
        else:
            n1 = fbm_2d(xx * 11.0, yy * 11.0, octaves=4, seed=seed)
            n2 = fbm_2d(xx * 24.0 + 3.1, yy * 24.0 + 1.7, octaves=3, seed=seed + 19)
            nug = np.clip(n1 * 0.75 + n2 * 0.35, 0.0, 1.0)
            col = np.array(lo_c, np.float32) * (1.0 - nug[..., None]) + np.array(hi_c, np.float32) * nug[..., None]
            h = 0.38 + nug * 0.46
            m_out = np.where(nug > 0.32, float(mv), float(mv) * 0.45)
            e_out = np.where(nug > 0.72, float(ev), 0.0)
            r_out = float(rv) + (1.0 - nug) * 44.0

        save_pbr_triplet(
            blocks_dir, stem,
            np.concatenate([np.clip(np.rint(np.clip(col, 0.0, 1.0) * 255.0), 0, 255).astype(np.uint8), np.full((res, res, 1), 255, dtype=np.uint8)], axis=-1),
            height_to_normal_dx(h, strength=4.2),
            np.stack([
                np.clip(np.rint(m_out), 0, 255).astype(np.uint8),
                np.clip(np.rint(e_out), 0, 255).astype(np.uint8),
                np.clip(np.rint(r_out), 0, 255).astype(np.uint8),
                np.full((res, res), 255, dtype=np.uint8)
            ], axis=-1)
        )


def build_pack_icon(pack_root: Path):
    blocks_dir = pack_root / "textures" / "blocks"
    res = 128
    yy, xx = np.meshgrid(np.linspace(-1.0, 1.0, res, dtype=np.float32), np.linspace(-1.0, 1.0, res, dtype=np.float32), indexing="ij")
    r = np.sqrt(xx * xx + yy * yy)

    bg = (
        np.array([0.08, 0.10, 0.15], np.float32) * (1.0 - np.clip(r * 0.45, 0.0, 0.65))[..., None]
        + np.array([0.12, 0.44, 0.36], np.float32) * np.exp(-(r ** 2) * 2.1)[..., None] * 0.55
    )
    outer_b = ((np.abs(xx) > 0.90) | (np.abs(yy) > 0.90)) & ((np.abs(xx) < 0.97) & (np.abs(yy) < 0.97))
    bg = np.where(outer_b[..., None], np.array([0.32, 0.94, 0.66], np.float32), bg)
    canvas = bg.copy()

    quad = [
        ("deepslate_diamond_ore.png",  14, 14),
        ("deepslate_emerald_ore.png",  68, 14),
        ("deepslate_gold_ore.png",     14, 68),
        ("deepslate_redstone_ore.png", 68, 68),
    ]
    for fname, ox, oy in quad:
        tile = np.array(Image.open(blocks_dir / fname).convert("RGB").resize((46, 46), Resample.LANCZOS), dtype=np.float32) / 255.0
        tile[:2, :, :] = np.clip(tile[:2, :, :] * 1.45 + 0.18, 0.0, 1.0)
        tile[-2:, :, :] = tile[-2:, :, :] * 0.55
        canvas[oy:oy + 46, ox:ox + 46] = tile

    u8 = np.concatenate([np.clip(np.rint(np.clip(canvas, 0.0, 1.0) * 255.0), 0, 255).astype(np.uint8), np.full((res, res, 1), 255, dtype=np.uint8)], axis=-1)
    Image.fromarray(u8).save(pack_root / "pack_icon.png", format="PNG", compress_level=5)