#include <stdio.h>
#include <stdlib.h>
#include "game.h"

static int failures = 0;
#define CHECK(cond, name) do { \
    if (cond) printf("[OK] %s\n", name); \
    else { printf("[FALHA] %s\n", name); failures++; } \
} while (0)

int main(void)
{
    Game g;
    unsigned in[MAX_PLAYERS] = {0, 0, 0, 0};
    float start_x;

    /* IN_RIGHT representa a direcao do analógico no controle real. */
    game_init(&g, 1);
    start_x = g.p[0].x;
    in[0] = IN_RIGHT;
    game_update(&g, in);
    game_update(&g, in);
    CHECK(g.p[0].x > start_x, "analógico para direita movimenta o personagem");

    /* As setas do direcional sao exclusivas dos menus. */
    game_init(&g, 1);
    start_x = g.p[0].x;
    in[0] = IN_MENU_RIGHT;
    game_update(&g, in);
    CHECK(g.p[0].x == start_x, "seta direita nao movimenta o personagem");

    /* Aproxima pela esquerda da plataforma principal enquanto cai. */
    game_init(&g, 1);
    g.p[0].x = 100.0f;
    g.p[0].y = 300.0f;
    g.p[0].vx = 12.0f;
    g.p[0].vy = 0.0f;
    g.p[0].on_ground = 0;
    in[0] = 0;
    game_update(&g, in);
    CHECK(g.p[0].ledge_grab == 1, "personagem agarra a lateral da plataforma");
    CHECK(g.p[0].vx == 0.0f && g.p[0].vy == 0.0f, "personagem fica pendurado sem cair");

    /* Pulo deve soltar a borda e impulsionar o personagem para cima e para dentro. */
    in[0] = IN_JUMP;
    game_update(&g, in);
    CHECK(g.p[0].ledge_grab == 0, "botao de pulo solta a borda");
    CHECK(g.p[0].vy < 0.0f, "salto da borda impulsiona para cima");
    CHECK(g.p[0].x > 112.0f, "salto da borda impulsiona para dentro da plataforma");

    printf("%d verificacoes, %d falhas\n", 5, failures);
    return failures ? EXIT_FAILURE : EXIT_SUCCESS;
}
