#include <stdio.h>
#include "game.h"
static int checks, fails;
#define C(x,n) do { checks++; if(x) printf("[OK] %s\n",n); else { fails++; printf("[FALHA] %s\n",n); } } while(0)
int main(void) {
    Game g; unsigned in[MAX_PLAYERS]={0}; int i;
    C(NUM_CHARS==5,"cinco personagens registrados");
    game_init(&g,2);
    C(g.map_id==0 && g.num_plat==4,"arena inicial carregada");
    game_set_map(&g,1); C(g.map_id==1 && g.plat[0].x==105,"Ruinas Celestes tem layout proprio");
    game_set_map(&g,2); C(g.map_id==2 && g.plat[0].x==125,"Forja Vulcanica tem layout proprio");
    game_set_map(&g,3); C(g.map_id==3 && g.num_plat==6,"Jardim Lunar tem seis plataformas");
    for(i=0;i<NUM_CHARS;i++) { game_set_char(&g,0,i); C(g.p[0].char_id==i && g_chars[i].name[0]!=0,"personagem selecionavel"); }
    for(i=2;i<5;i++) {
        game_init(&g,2); game_set_char(&g,0,i); g.p[0].x=200; g.p[0].y=276; g.p[0].on_ground=1;
        in[0]=IN_TRIANGLE|IN_RIGHT; game_update(&g,in);
        C(g.p[0].attack_kind==2 && g.p[0].attack_timer>0,"especial direcional inicia para novo personagem");
        in[0]=0;
    }
    printf("%d verificacoes, %d falhas\n",checks,fails); return fails?1:0;
}
