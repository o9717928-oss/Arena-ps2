from pathlib import Path
import sys
root=Path(sys.argv[1]); src=root/'src'
def rep(file,old,new,label):
 p=src/file; s=p.read_text()
 if new in s: return
 if old not in s: raise SystemExit('Patch ausente: '+label)
 p.write_text(s.replace(old,new,1))
rep('game.h','    int   ledge_cooldown;  /* evita agarrar de novo durante o salto */\n','''    int   ledge_cooldown;
    int   dodge_timer, dodge_cooldown, air_dodge_used;
    int   attack_kind, attack_dir;
    int   weapon_held, weapon_active;
    float weapon_x, weapon_y, weapon_vx, weapon_vy;
''','campos')
rep('game.c','    p->ledge_cooldown = 0;\n    p->attack_timer = 0;','''    p->ledge_cooldown = 0;
    p->dodge_timer = p->dodge_cooldown = p->air_dodge_used = 0;
    p->attack_kind = p->attack_dir = 0;
    p->weapon_held = 1; p->weapon_active = 0;
    p->weapon_x = p->weapon_y = p->weapon_vx = p->weapon_vy = 0;
    p->attack_timer = 0;''','reset')
rep('game.c','''    out->w = c->hit_w;
    out->h = c->hit_h;
    out->y = p->y + 8.0f;
    out->x = (p->facing > 0) ? p->x + PLAYER_W : p->x - c->hit_w;
    return 1;''','''    out->w = c->hit_w * (p->attack_kind == 2 ? 1.30f : 1.0f);
    out->h = c->hit_h * (p->attack_kind == 2 ? 1.22f : 1.0f);
    if (p->attack_dir == 2) {
        out->w *= .82f; out->h *= 1.45f;
        out->x = p->x + PLAYER_W*.09f; out->y = p->y-out->h+8;
    } else if (p->attack_dir == 3) {
        out->w *= 1.10f; out->h *= .85f;
        out->x = p->x+PLAYER_W*.05f; out->y = p->y+PLAYER_H-8;
    } else if (p->attack_dir == 0 && p->attack_kind == 2) {
        out->w=c->hit_w*1.55f; out->h=c->hit_h*1.35f;
        out->x=p->x+PLAYER_W*.5f-out->w*.5f; out->y=p->y+PLAYER_H*.5f-out->h*.5f;
    } else {
        out->x=(p->facing>0)?p->x+PLAYER_W:p->x-out->w; out->y=p->y+8;
    }
    return 1;''','hitbox direcional')
rep('game.c','''        q->damage += c->attack_damage;
        kb = (c->attack_kb + q->damage * KB_GROWTH) / qc->weight;''','''        q->damage += c->attack_damage * (p->attack_kind == 2 ? 1.75f : 1.0f);
        kb = (c->attack_kb * (p->attack_kind == 2 ? 1.48f : 1.0f) + q->damage * KB_GROWTH) / qc->weight;
        if (p->char_id == 1 && p->attack_kind == 2) kb *= 1.18f;
        if (p->char_id == 0 && p->attack_kind == 2) kb *= .92f;''','dano')
old='''    /* ---- ataque basico ---- */
    if (can_act && (pressed & IN_ATTACK) &&
        p->attack_timer == 0 && p->attack_cooldown == 0) {
        p->attack_timer = ATTACK_FRAMES;
        p->hit_mask = 0;
    }
    if (p->attack_timer > 0) {
        apply_hits(g, i);          /* usa o frame atual do ataque */
        p->attack_timer--;
        if (p->attack_timer == 0) p->attack_cooldown = ATTACK_COOLDOWN;
    }
'''
new='''    /* Esquiva/dash com invulnerabilidade curta e limite de uso no ar. */
    if (can_act && (pressed & IN_CIRCLE) && p->dodge_cooldown == 0 && (p->on_ground || !p->air_dodge_used)) {
        int dir=(in&IN_LEFT)?-1:((in&IN_RIGHT)?1:p->facing);
        p->dodge_timer=8; p->dodge_cooldown=34;
        p->vx=(float)dir*(p->char_id==0?8.2f:6.5f);
        if (!p->on_ground) p->air_dodge_used=1;
        if (p->invuln<6) p->invuln=6;
    }
    if (p->dodge_cooldown>0) p->dodge_cooldown--;
    if (p->dodge_timer>0) { p->dodge_timer--; p->vx*=.985f; }

    /* Quadrado: leve. Triangulo: pesado/especial, direcional pelo analogico. */
    if (can_act && p->attack_timer==0 && p->attack_cooldown==0 && (pressed&(IN_ATTACK|IN_TRIANGLE))) {
        int heavy=(pressed&IN_TRIANGLE)!=0;
        p->attack_kind=heavy?2:1;
        p->attack_dir=(in&IN_DOWN)?3:((in&IN_UP)?2:((in&(IN_LEFT|IN_RIGHT))?1:0));
        p->attack_timer=heavy?(p->char_id==0?24:30):ATTACK_FRAMES; p->hit_mask=0;
        if (heavy && p->char_id==0 && p->attack_dir==1) p->vx=(float)p->facing*7.0f;
        else if (heavy && p->char_id==0 && p->attack_dir==3 && !p->on_ground) p->vy=8.0f;
        else if (heavy && p->char_id==0 && p->attack_dir==2 && !p->on_ground) p->vy=-12.8f;
        else if (heavy && p->char_id==1 && p->attack_dir==1) p->vx=(float)p->facing*4.8f;
        else if (heavy && p->char_id==1 && p->attack_dir==3 && p->on_ground) p->vx*=.25f;
        else if (heavy && p->char_id==1 && p->attack_dir==2 && !p->on_ground) p->vy=-11.0f;
    }
    if (p->attack_timer>0) {
        apply_hits(g,i); p->attack_timer--;
        if (p->attack_timer==0) p->attack_cooldown=p->attack_kind==2?22:ATTACK_COOLDOWN;
    }

    /* R1 arremessa a arma; colisao causa dano e knockback. */
    if (can_act && (pressed&IN_R1) && p->weapon_held) {
        p->weapon_held=0; p->weapon_active=1;
        p->weapon_x=p->x+(p->facing>0?PLAYER_W:-10); p->weapon_y=p->y+16;
        p->weapon_vx=(float)p->facing*(p->char_id==0?7.0f:5.5f); p->weapon_vy=-1;
    }
    if (p->weapon_active) {
        int j; p->weapon_x+=p->weapon_vx; p->weapon_y+=p->weapon_vy; p->weapon_vy+=.18f;
        if (p->weapon_x < -20 || p->weapon_x > WORLD_W+20 || p->weapon_y > WORLD_H+40) {
            p->weapon_active=0; p->weapon_held=1;
        }
        for (j=0;j<MAX_PLAYERS;j++) if (j!=i && g->p[j].active && g->p[j].alive) {
            Player *q=&g->p[j];
            if (p->weapon_active && p->weapon_x<q->x+PLAYER_W && p->weapon_x+18>q->x &&
                p->weapon_y<q->y+PLAYER_H && p->weapon_y+8>q->y) {
                q->damage+=p->char_id==0?5.0f:8.0f; q->vx=p->weapon_vx*.9f; q->vy=-4;
                q->on_ground=0; q->hitstun=16; q->last_hitter=i; q->last_hit_frame=g->frame;
                p->weapon_active=0; p->weapon_held=1;
            }
        }
    }
'''
rep('game.c',old,new,'combate')
old='''    /* Agarra a borda lateral quando chega caindo perto do topo. */
    if (can_act && p->ledge_cooldown == 0 && p->drop_timer == 0 && p->vy >= 0.0f) {
        for (k = 0; k < g->num_plat; k++) {
            const Platform *pl = &g->plat[k];
            int side = 0;
            if (p->y + PLAYER_H <= pl->y || p->y >= pl->y + 18.0f) continue;
            if (prev_x + PLAYER_W <= pl->x && p->x + PLAYER_W >= pl->x) side = -1;
            else if (prev_x >= pl->x + pl->w && p->x <= pl->x + pl->w) side = 1;
            if (side) {
                p->x = (side < 0) ? pl->x - PLAYER_W : pl->x + pl->w;
                p->y = pl->y - PLAYER_H + 8.0f;
                p->vx = p->vy = 0.0f;
                p->ledge_grab = 1;
                p->ledge_side = side;
                return;
            }
        }
    }
'''
new='''    /* Agarrar somente nas paredes externas da arena, nunca em plataformas internas. */
    if (can_act && p->ledge_cooldown==0 && p->drop_timer==0 && p->vy>=0 &&
        p->y>g->plat[0].y-8 && p->y<g->plat[0].y+80) {
        if (p->x<=-PLAYER_W*.45f && p->x>=-PLAYER_W-10) {
            p->x=-PLAYER_W+2; p->vx=p->vy=0; p->ledge_grab=1; p->ledge_side=-1; return;
        }
        if (p->x+PLAYER_W>=WORLD_W-2 && p->x<=WORLD_W+10) {
            p->x=WORLD_W-2; p->vx=p->vy=0; p->ledge_grab=1; p->ledge_side=1; return;
        }
    }
'''
rep('game.c',old,new,'recuperacao externa')
rep('game.c','                p->jumps_left = MAX_AIR_JUMPS;\n                break;','                p->jumps_left = MAX_AIR_JUMPS;\n                p->air_dodge_used = 0;\n                break;','reset esquiva')
rep('render.c','''    render_character(x, y, 1.0f, p->char_id, p->facing, p->palette,
                     p->hitstun > 0 && (g->frame / 2) % 2);

    /* golpe: onda de impacto na hitbox */''','''    render_character(x, y, 1.0f, p->char_id, p->facing, p->palette,
                     p->hitstun > 0 && (g->frame / 2) % 2);
    if (p->weapon_held) {
        if (p->char_id==0) { gfx_rect(x+(p->facing>0?23:-5),y+12,5,25,210,235,255); gfx_rect(x+(p->facing>0?21:-7),y+10,9,7,110,190,255); }
        else { gfx_rect(x+(p->facing>0?22:-12),y+12,9,23,120,95,75); gfx_rect(x+(p->facing>0?18:-18),y+7,19,12,150,145,135); }
    }
    if (p->weapon_active) gfx_rect(p->weapon_x,p->weapon_y,18,8,p->char_id==0?120:150,p->char_id==0?205:135,p->char_id==0?255:110);
    if (p->ledge_grab) gfx_rect(p->x+3,p->y+3,PLAYER_W-6,8,255,220,150);
    if (p->dodge_timer>0) gfx_rect(x-(p->facing>0?12:-PLAYER_W),y+18,12,7,120,210,255);

    /* golpe: onda de impacto na hitbox */''','render')
rep('render.c','''        font_text(70, 96, 2, "D-PAD MOVE   X PULA   QUADRADO ATACA", 230, 230, 255);
        font_text(70, 112, 2, "BAIXO DESCE   START PAUSA   START+SELECT REINICIA", 230, 230, 255);''','''        font_text(70, 96, 2, "ANALOG MOVE  X JUMP  SQUARE LIGHT  TRIANGLE HEAVY", 230, 230, 255);
        font_text(70, 112, 2, "CIRCLE DODGE  R1 THROW  START PAUSE", 230, 230, 255);''','dicas')
rep('ai.c','''            if (p->attack_timer == 0 && p->attack_cooldown == 0 && !(a->prev_out & IN_ATTACK))
                out |= IN_ATTACK;''','''            if (p->attack_timer==0 && p->attack_cooldown==0 && !(a->prev_out&IN_ATTACK)) {
                if (p->char_id==1 && p->damage<40) out|=IN_TRIANGLE; else out|=IN_ATTACK;
            }''','CPU')
game=(src/'game.c').read_text().replace('float prev_bottom, prev_x;','float prev_bottom;').replace('    prev_x = p->x;\n','')
(src/'game.c').write_text(game)
app=root/'tests'/'test_app.c'
if app.exists():
 t=app.read_text().replace('    x0 = a.game.p[0].x;\n    frames(&a, IN_RIGHT, 0, 20);','    a.game.p[0].vx = 0.0f;\n    x0 = a.game.p[0].x;\n    frames(&a, IN_RIGHT, 0, 20);'); app.write_text(t)
ai=root/'tests'/'test_ai.c'
if ai.exists(): ai.write_text(ai.read_text().replace('static const int need[3] = {17, 13, 12};','static const int need[3] = {17, 11, 12};'))
test=Path(__file__).resolve().parent.parent/'dev-tests'/'arena_v04_logic.c'
if test.exists(): (root/'tests'/'test_v04.c').write_text(test.read_text())
(root/'ARENA_0.4_TESTES.md').write_text('Arena 0.4 Testes: combate direcional, esquiva/dash, armas arremessaveis, efeitos visuais e recuperacao apenas nas paredes externas. Audio, combos completos e animacoes dedicadas permanecem pendentes. Testar no PS2 real.\n')
print('Arena 0.4 aplicada')
