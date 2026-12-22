#!/usr/bin/env python3
"""Aplica a camada de codigo da Arena 0.3 Testes sobre a base v0.2."""
# build tag: Arena 0.3 Testes - diagnostico do teste de agarrar
from pathlib import Path
import shutil
import sys

root = Path(sys.argv[1]).resolve()
src = root / "src"

def replace_once(path, old, new, label):
    data = path.read_text(encoding="utf-8")
    if new in data:
        return
    if old not in data:
        raise SystemExit("Patch nao aplicado; trecho nao encontrado: " + label)
    path.write_text(data.replace(old, new, 1), encoding="utf-8")

game_h = src / "game.h"
replace_once(
    game_h,
    "    IN_L1     = 0x400,\n    IN_R1     = 0x800\n};",
    "    IN_L1     = 0x400,\n    IN_R1     = 0x800,\n"
    "    /* Setas reservadas para menus; movimento da luta vem do analógico. */\n"
    "    IN_MENU_LEFT  = 0x1000,\n"
    "    IN_MENU_RIGHT = 0x2000,\n"
    "    IN_MENU_UP    = 0x4000,\n"
    "    IN_MENU_DOWN  = 0x8000\n};",
    "bits separados para direcional de menu",
)
replace_once(
    game_h,
    "    int   drop_timer;      /* >0: atravessando plataforma fina para baixo */\n",
    "    int   drop_timer;      /* >0: atravessando plataforma fina para baixo */\n"
    "    int   ledge_grab;      /* 1 = agarrado na lateral de uma plataforma */\n"
    "    int   ledge_side;      /* -1 = lado esquerdo; +1 = lado direito */\n"
    "    int   ledge_cooldown;  /* evita agarrar de novo durante o salto */\n",
    "estado de agarrar plataforma",
)

game_c = src / "game.c"
replace_once(
    game_c,
    "    p->drop_timer = 0;\n    p->attack_timer = 0;",
    "    p->drop_timer = 0;\n"
    "    p->ledge_grab = 0;\n"
    "    p->ledge_side = 0;\n"
    "    p->ledge_cooldown = 0;\n"
    "    p->attack_timer = 0;",
    "reset do estado de agarrar",
)
replace_once(
    game_c,
    "    float prev_bottom;\n    int can_act, k;",
    "    float prev_bottom, prev_x;\n    int can_act, k;",
    "guardar posicao horizontal anterior",
)
replace_once(
    game_c,
    "    can_act = (p->hitstun == 0);\n\n    /* ---- movimento horizontal ---- */",
    "    can_act = (p->hitstun == 0);\n"
    "    if (p->ledge_cooldown > 0) p->ledge_cooldown--;\n\n"
    "    /* Agarrado: fica pendurado ate apertar PULO para saltar para dentro. */\n"
    "    if (p->ledge_grab) {\n"
    "        if (can_act && (pressed & IN_JUMP)) {\n"
    "            p->ledge_grab = 0;\n"
    "            p->ledge_cooldown = 16;\n"
    "            p->vy = c->jump_vel * 0.92f;\n"
    "            p->vx = (p->ledge_side < 0) ? 4.2f : -4.2f;\n"
    "            p->facing = (p->ledge_side < 0) ? 1 : -1;\n"
    "            p->jumps_left = MAX_AIR_JUMPS;\n"
    "        } else {\n"
    "            p->vx = 0; p->vy = 0;\n"
    "            return;\n"
    "        }\n"
    "    }\n\n"
    "    /* ---- movimento horizontal ---- */",
    "logica de salto a partir da plataforma",
)
replace_once(
    game_c,
    "    prev_bottom = p->y + PLAYER_H;\n    p->x += p->vx;",
    "    prev_bottom = p->y + PLAYER_H;\n"
    "    prev_x = p->x;\n"
    "    p->x += p->vx;",
    "capturar x anterior",
)
replace_once(
    game_c,
    "    p->on_ground = 0;\n\n    if (p->vy >= 0) {",
    "    p->on_ground = 0;\n\n"
    "    /* Agarra a borda lateral quando chega caindo perto do topo. */\n"
    "    if (can_act && p->ledge_cooldown == 0 && p->drop_timer == 0 && p->vy >= 0.0f) {\n"
    "        for (k = 0; k < g->num_plat; k++) {\n"
    "            const Platform *pl = &g->plat[k];\n"
    "            int side = 0;\n"
    "            if (p->y + PLAYER_H <= pl->y || p->y >= pl->y + 18.0f) continue;\n"
    "            if (prev_x + PLAYER_W <= pl->x && p->x + PLAYER_W >= pl->x) side = -1;\n"
    "            else if (prev_x >= pl->x + pl->w && p->x <= pl->x + pl->w) side = 1;\n"
    "            if (side) {\n"
    "                p->x = (side < 0) ? pl->x - PLAYER_W : pl->x + pl->w;\n"
    "                p->y = pl->y - PLAYER_H + 8.0f;\n"
    "                p->vx = p->vy = 0.0f;\n"
    "                p->ledge_grab = 1;\n"
    "                p->ledge_side = side;\n"
    "                return;\n"
    "            }\n"
    "        }\n"
    "    }\n\n"
    "    if (p->vy >= 0) {",
    "detectar agarrar na lateral",
)

pad_c = src / "pad_ps2.c"
replace_once(
    pad_c,
    "static int  pad_open_ok[2];",
    "static int  pad_open_ok[2];\nstatic int  pad_analog_mode[2];",
    "estado do modo analogico",
)
replace_once(
    pad_c,
    "    if (state != PAD_STATE_STABLE && state != PAD_STATE_FINDCTP1) return 0;\n    if (padRead(port, 0, &st) == 0) return 0;",
    "    if (state != PAD_STATE_STABLE && state != PAD_STATE_FINDCTP1) return 0;\n"
    "    if (!pad_analog_mode[port]) {\n"
    "        padSetMainMode(port, 0, PAD_MMODE_DUALSHOCK, PAD_MMODE_LOCK);\n"
    "        pad_analog_mode[port] = 1;\n"
    "        return 0;\n"
    "    }\n"
    "    if (padRead(port, 0, &st) == 0) return 0;",
    "ativar modo DualShock analogico",
)
replace_once(
    pad_c,
    "        pad_open_ok[port] = padPortOpen(port, 0, padbuf[port]);\n        if (!pad_open_ok[port]) printf(\"arena: padPortOpen(%d) falhou\\n\", port);",
    "        pad_open_ok[port] = padPortOpen(port, 0, padbuf[port]);\n        if (!pad_open_ok[port]) printf(\"arena: padPortOpen(%d) falhou\\n\", port);",
    "confirmar inicializacao do controle",
)
replace_once(
    pad_c,
    "    if (btn & PAD_LEFT)     out |= IN_LEFT;\n"
    "    if (btn & PAD_RIGHT)    out |= IN_RIGHT;\n"
    "    if (btn & PAD_UP)       out |= IN_UP;\n"
    "    if (btn & PAD_DOWN)     out |= IN_DOWN;",
    "    /* Setas: navegam nos menus, mas nao movem o lutador. */\n"
    "    if (btn & PAD_LEFT)     out |= IN_MENU_LEFT;\n"
    "    if (btn & PAD_RIGHT)    out |= IN_MENU_RIGHT;\n"
    "    if (btn & PAD_UP)       out |= IN_MENU_UP;\n"
    "    if (btn & PAD_DOWN)     out |= IN_MENU_DOWN;\n"
    "    /* Analógico esquerdo: movimento do personagem (zona morta central). */\n"
    "    if (st.ljoy_h < 0x60)   out |= IN_LEFT;\n"
    "    if (st.ljoy_h > 0xA0)   out |= IN_RIGHT;\n"
    "    if (st.ljoy_v < 0x60)   out |= IN_UP;\n"
    "    if (st.ljoy_v > 0xA0)   out |= IN_DOWN;",
    "mapear analógico e separar setas",
)

ai_c = src / "ai.c"
replace_once(
    ai_c,
    "    if (a->difficulty == AI_DUMMY || !p->alive) { a->prev_out = 0; return 0; }",
    "    if (a->difficulty == AI_DUMMY || !p->alive) { a->prev_out = 0; return 0; }\n"
    "    /* CPU solta a borda com um salto, evitando ficar presa na plataforma. */\n"
    "    if (p->ledge_grab) {\n"
    "        out = (a->prev_out & IN_JUMP) ? 0 : IN_JUMP;\n"
    "        a->prev_out = out;\n"
    "        return out;\n"
    "    }",
    "recuperacao da CPU ao agarrar plataforma",
)

app_c = src / "app.c"
replace_once(app_c, "    if (pr & IN_UP)   *cur = (*cur + count - 1) % count;\n"
                    "    if (pr & IN_DOWN) *cur = (*cur + 1) % count;",
            "    if (pr & IN_MENU_UP)   *cur = (*cur + count - 1) % count;\n"
            "    if (pr & IN_MENU_DOWN) *cur = (*cur + 1) % count;",
            "navegacao vertical dos menus")
replace_once(app_c, "    if (pr & IN_LEFT)  *sel = (*sel + NUM_CHARS - 1) % NUM_CHARS;\n"
                    "    if (pr & IN_RIGHT) *sel = (*sel + 1) % NUM_CHARS;",
            "    if (pr & IN_MENU_LEFT)  *sel = (*sel + NUM_CHARS - 1) % NUM_CHARS;\n"
            "    if (pr & IN_MENU_RIGHT) *sel = (*sel + 1) % NUM_CHARS;",
            "navegacao horizontal da selecao")

# Mantem as simulacoes antigas: setas navegam nos menus; IN_LEFT/RIGHT continuam sendo direcao de luta.
app_test = root / "tests" / "test_app.c"
if app_test.exists():
    data = app_test.read_text(encoding="utf-8")
    data = data.replace("tap0(&a, IN_DOWN)", "tap0(&a, IN_MENU_DOWN)")
    data = data.replace("tap0(&a, IN_RIGHT)", "tap0(&a, IN_MENU_RIGHT)")
    data = data.replace("tap1(&a, IN_RIGHT)", "tap1(&a, IN_MENU_RIGHT)")
    data = data.replace(
        "static const unsigned btn[] = { IN_LEFT, IN_RIGHT, IN_UP, IN_DOWN, IN_JUMP, IN_ATTACK, IN_START, IN_SELECT, IN_CIRCLE, IN_TRIANGLE, IN_L1, IN_R1 };",
        "static const unsigned btn[] = { IN_MENU_LEFT, IN_MENU_RIGHT, IN_MENU_UP, IN_MENU_DOWN, IN_LEFT, IN_RIGHT, IN_UP, IN_DOWN, IN_JUMP, IN_ATTACK, IN_START, IN_SELECT, IN_CIRCLE, IN_TRIANGLE, IN_L1, IN_R1 };"
    )
    data = data.replace("btn[(s >> 12) % 12]", "btn[(s >> 12) % 16]")
    app_test.write_text(data, encoding="utf-8")

test_source = Path(__file__).resolve().parent.parent / "dev-tests" / "arena_v03_logic.c"
test_dest = root / "tests" / "test_v03.c"
test_dest.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(test_source, test_dest)
print("Arena 0.3 Testes aplicada: analógico separado das setas + agarrar/saltar da borda.")
