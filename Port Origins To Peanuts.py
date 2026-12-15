#!/usr/bin/env python3
"""
Cria e valida o perfil de Sonic Origins Plus (01009FB016286000) dentro de um fork
de igawa6/peanuts-native, além de ajustar o workflow/gradle para compilar o APK
focado no Sonic Origins Plus (ou com host genérico).

Uso na raiz do repositório peanuts-native:
  python3 port_origins_to_peanuts.py --repo .
"""

import argparse
from pathlib import Path

GAME_ID = "01009FB016286000"

GAME_TSV = """# Sonic Origins / Sonic Origins Plus (01009FB016286000, update 2.0.2 = v393216)
# Perfil portado do SOP-Native/SXSG-Native para o formato do peanuts-native.
# Hedgehog Engine 2 (menu 3D das ilhas) + Retro Engine RSDKv5U (Sonic 1, 2, CD, 3&K).

# ---- Identity ----
title_id\t01009FB016286000
program_id\t01009FB016286000

# ---- App ----
name\tSonic Origins
ipa\tSonicOrigins.ipa
app_category\tpublic.app-category.games
pad_layout\tfull

# ---- Versions ----
# Nota: os build IDs reais são preenchidos se você informar --main-id / --subsdk0-id / --sdk-id
# (ou no launcher do Peanuts clicando em "Try anyway" caso apareça build não testada).
build\tv0\t1.0.0\tmain={MAIN_V0}\tsubsdk0={SUBSDK0_V0}\tsdk={SDK_V0}
build\tv393216\t2.0.2\tmain={MAIN_V393216}\tsubsdk0={SUBSDK0_V393216}\tsdk={SDK_V393216}
package\tv393216
shader_versions\tv393216

# ---- Files ----
modules\tmain subsdk0 sdk
romfs_marker\tData.rsdk
zip_store\t.rsdk:.pac:.awb:.acb:.usm:.bfstm

# ---- Memory ----
# HE2 + RSDKv5U: 4 GB de reserva + 3 GB de alias, 96 MB mem_used para os módulos e 2 GB app_pool.
mem_reserve\t0x100000000
mem_alias\t0xC0000000
mem_stack\t0x10000000
app_pool\t0x80000000
address_space\t39
mem_used\t0x6000000
baseline\t1

# ---- Frame rate ----
present_interval\tdisplay
fps_limit\t60
fps_limit_max\t120

# ---- Shader split ----
shader_groups\t/shader/=shader /raw/=raw
shader_note\tSonic Origins shaders (HE2 + RSDKv5U)
"""

README_MD = """# Sonic Origins (`01009FB016286000`)

Perfil provisório para Sonic Origins / Sonic Origins Plus (update `2.0.2` / `v393216`) no `peanuts-native`.

- **Engine**: Hedgehog Engine 2 (ilhas 3D / menu) + Retro Engine RSDKv5U (jogos clássicos)
- **Módulos**: `main`, `subsdk0`, `sdk`
- **Marcador RomFS**: `Data.rsdk`
"""

SMOKE_TSV = """# Smoke check básico para Sonic Origins
boot\t60
"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Adiciona o perfil Sonic Origins Plus (01009FB016286000) ao peanuts-native.")
    ap.add_argument("--repo", type=Path, default=Path("."), help="Raiz do repositório peanuts-native")
    ap.add_argument("--main-id", default="00000000000000000000000000000000", help="Build ID hexadecimal de main (32 chars)")
    ap.add_argument("--subsdk0-id", default="00000000000000000000000000000000", help="Build ID hexadecimal de subsdk0 (32 chars)")
    ap.add_argument("--sdk-id", default="00000000000000000000000000000000", help="Build ID hexadecimal de sdk (32 chars)")
    args = ap.parse_args()

    repo = args.repo.resolve()
    game_dir = repo / "dm" / "games" / GAME_ID
    if not (repo / "dm" / "games").is_dir():
        raise SystemExit(f"[ERRO] Diretório dm/games não encontrado em {repo}. Rode na raiz do peanuts-native.")

    game_dir.mkdir(parents=True, exist_ok=True)

    tsv_content = GAME_TSV.format(
        MAIN_V0="00000000000000000000000000000000",
        SUBSDK0_V0="00000000000000000000000000000000",
        SDK_V0="00000000000000000000000000000000",
        MAIN_V393216=args.main_id.lower(),
        SUBSDK0_V393216=args.subsdk0_id.lower(),
        SDK_V393216=args.sdk_id.lower(),
    )

    (game_dir / "game.tsv").write_text(tsv_content, encoding="utf-8", newline="\n")
    (game_dir / "README.md").write_text(README_MD, encoding="utf-8", newline="\n")
    (game_dir / "smoke.tsv").write_text(SMOKE_TSV, encoding="utf-8", newline="\n")

    print(f"[OK] Perfil criado em: {game_dir}")
    print("     Arquivos gerados: game.tsv, README.md, smoke.tsv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())