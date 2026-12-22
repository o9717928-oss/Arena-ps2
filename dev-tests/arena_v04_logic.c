#include <stdio.h>
#include <stdlib.h>
#include "game.h"
static int fails=0,checks=0;
#define CHECK(x,n) do { checks++; if(x) printf("[OK] %s\n",n); else { printf("[FALHA] %s\n",n); fails++; } } while(0)
int main(void) {
 Game g; unsigned in[MAX_PLAYERS]={0}; float light,heavy;
 game_init(&g,1); g.p[0].x=130; g.p[0].y=200; g.p[0].vx=15; g.p[0].on_ground=0;
 game_update(&g,in); CHECK(!g.p[0].ledge_grab,"plataformas internas nao agarram");
 game_init(&g,1); g.p[0].x=-15; g.p[0].y=330; g.p[0].on_ground=0;
 game_update(&g,in); CHECK(g.p[0].ledge_grab&&g.p[0].ledge_side==-1,"parede externa esquerda agarra");
 in[0]=IN_JUMP; game_update(&g,in); CHECK(!g.p[0].ledge_grab&&g.p[0].vx>0&&g.p[0].vy<0,"salto retorna da esquerda");
 in[0]=0; game_init(&g,1); g.p[0].x=630; g.p[0].y=330; g.p[0].on_ground=0;
 game_update(&g,in); CHECK(g.p[0].ledge_grab&&g.p[0].ledge_side==1,"parede externa direita agarra");
 in[0]=IN_JUMP; game_update(&g,in); CHECK(!g.p[0].ledge_grab&&g.p[0].vx<0,"salto retorna da direita");
 in[0]=0; game_init(&g,1); in[0]=IN_CIRCLE|IN_RIGHT; game_update(&g,in);
 CHECK(g.p[0].dodge_timer>0&&g.p[0].vx>g_chars[0].run_speed,"esquiva cria dash"); CHECK(g.p[0].invuln>0,"esquiva protege por alguns frames");
 game_init(&g,2); g.p[0].x=200; g.p[1].x=236; g.p[0].y=g.p[1].y=276; g.p[1].invuln=0;
 in[0]=IN_ATTACK; for(int i=0;i<12;i++) game_update(&g,in); light=g.p[1].damage;
 game_init(&g,2); g.p[0].x=200; g.p[1].x=236; g.p[0].y=g.p[1].y=276; g.p[1].invuln=0;
 in[0]=IN_TRIANGLE; for(int j=0;j<22;j++) game_update(&g,in); heavy=g.p[1].damage;
 CHECK(heavy>light&&light>0,"pesado causa mais dano que leve");
 in[0]=0; game_init(&g,2); g.p[0].x=200; g.p[1].x=250; g.p[0].y=g.p[1].y=276; g.p[1].invuln=0;
 in[0]=IN_R1; for(int k=0;k<12;k++) game_update(&g,in); CHECK(g.p[1].damage>0,"arma arremessada causa dano");
 printf("%d verificacoes, %d falhas\n",checks,fails); return fails?1:0;
}
