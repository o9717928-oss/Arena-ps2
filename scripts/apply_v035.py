from pathlib import Path
import sys
r=Path(sys.argv[1]); s=r/'src'
def patch(f,a,b):
 p=s/f; t=p.read_text()
 if b in t:return
 if a not in t:raise SystemExit('0.3.5 patch mismatch: '+f)
 p.write_text(t.replace(a,b,1))
patch('game.h','#define MAX_PLATFORMS 6\n#define NUM_MAPS 4','#define MAX_PLATFORMS 8\n#define NUM_MAPS 6')
old='''    if (map_id == 0) { /* Ilha do Crepusculo */
        g->plat[0]=(Platform){140,320,360,28,1}; g->plat[1]=(Platform){170,230,110,10,0};
        g->plat[2]=(Platform){360,230,110,10,0}; g->plat[3]=(Platform){265,150,110,10,0}; g->num_plat=4;
    } else if (map_id == 1) { /* Ruinas Celestes */
        g->plat[0]=(Platform){105,330,430,26,1}; g->plat[1]=(Platform){70,245,130,10,0};
        g->plat[2]=(Platform){440,245,130,10,0}; g->plat[3]=(Platform){250,175,140,10,0}; g->num_plat=4;
    } else if (map_id == 2) { /* Forja Vulcanica */
        g->plat[0]=(Platform){125,325,390,30,1}; g->plat[1]=(Platform){185,245,95,10,0};
        g->plat[2]=(Platform){360,245,95,10,0}; g->plat[3]=(Platform){285,145,70,10,0}; g->num_plat=4;
    } else { /* Jardim Lunar */
        g->plat[0]=(Platform){90,325,460,26,1}; g->plat[1]=(Platform){145,245,115,10,0};
        g->plat[2]=(Platform){380,245,115,10,0}; g->plat[3]=(Platform){260,175,120,10,0};
        g->plat[4]=(Platform){15,295,70,9,0}; g->plat[5]=(Platform){555,295,70,9,0}; g->num_plat=6;
    }'''
new='''    if(map_id==0){g->plat[0]=(Platform){52,314,536,48,1};g->plat[1]=(Platform){86,238,132,12,0};g->plat[2]=(Platform){422,238,132,12,0};g->plat[3]=(Platform){248,166,144,12,0};g->plat[4]=(Platform){8,286,66,10,0};g->plat[5]=(Platform){566,286,66,10,0};g->num_plat=6;}
    else if(map_id==1){g->plat[0]=(Platform){48,316,544,46,1};g->plat[1]=(Platform){30,236,150,12,0};g->plat[2]=(Platform){460,236,150,12,0};g->plat[3]=(Platform){244,164,152,12,0};g->plat[4]=(Platform){190,264,90,10,0};g->plat[5]=(Platform){360,264,90,10,0};g->num_plat=6;}
    else if(map_id==2){g->plat[0]=(Platform){56,316,528,48,1};g->plat[1]=(Platform){110,248,112,12,0};g->plat[2]=(Platform){418,248,112,12,0};g->plat[3]=(Platform){248,168,144,12,0};g->plat[4]=(Platform){8,286,76,10,0};g->plat[5]=(Platform){556,286,76,10,0};g->num_plat=6;}
    else if(map_id==3){g->plat[0]=(Platform){44,316,552,46,1};g->plat[1]=(Platform){120,238,116,12,0};g->plat[2]=(Platform){404,238,116,12,0};g->plat[3]=(Platform){260,164,120,12,0};g->plat[4]=(Platform){12,280,78,10,0};g->plat[5]=(Platform){550,280,78,10,0};g->num_plat=6;}
    else if(map_id==4){g->plat[0]=(Platform){62,316,516,48,1};g->plat[1]=(Platform){12,246,126,12,0};g->plat[2]=(Platform){502,246,126,12,0};g->plat[3]=(Platform){196,204,104,12,0};g->plat[4]=(Platform){340,204,104,12,0};g->plat[5]=(Platform){258,128,124,12,0};g->plat[6]=(Platform){260,270,120,10,0};g->num_plat=7;}
    else{g->plat[0]=(Platform){42,316,556,48,1};g->plat[1]=(Platform){18,246,128,12,0};g->plat[2]=(Platform){494,246,128,12,0};g->plat[3]=(Platform){164,190,112,12,0};g->plat[4]=(Platform){364,190,112,12,0};g->plat[5]=(Platform){262,116,116,12,0};g->plat[6]=(Platform){260,270,120,10,0};g->plat[7]=(Platform){260,224,120,10,0};g->num_plat=8;}'''
patch('game.c',old,new)
patch('ui.c','static const char *const MAP_NAMES[NUM_MAPS] = { "ILHA DO CREPUSCULO", "RUINAS CELESTES", "FORJA VULCANICA", "JARDIM LUNAR" };','static const char *const MAP_NAMES[NUM_MAPS] = { "ILHA CREPUSCULO", "RUINAS CELESTES", "FORJA VULCANICA", "JARDIM LUNAR", "ARQUIPELAGO VENTOS", "BASTIAO NUVENS" };')
old='''static void draw_map_select(const App *a)
{
    int i; menu_bg(a->t); heading("SELECIONE A ARENA",28);
    for(i=0;i<NUM_MAPS;i++) {
        float x=24+i*151.0f, y=115; int active=(i==a->map_cur);
        panel(x,y,136,190,active?255:80,active?190:110,active?80:180);
        if(i==0) { gfx_rect(x+12,y+118,112,12,95,160,90); gfx_rect(x+30,y+88,76,8,160,170,210); }
        else if(i==1) { gfx_rect(x+12,y+118,112,12,115,125,160); gfx_rect(x+12,y+85,30,8,180,190,220); gfx_rect(x+94,y+85,30,8,180,190,220); }
        else if(i==2) { gfx_rect(x+12,y+118,112,12,155,70,35); gfx_rect(x+48,y+90,40,8,255,110,30); }
        else { gfx_rect(x+12,y+118,112,12,70,115,105); gfx_rect(x+38,y+80,60,8,190,150,230); }
        font_text_center(x+68,y+153,2,MAP_NAMES[i],255,230,170);
        if(active) font_text_center(x+68,y+174,2,"SELECIONADO",120,255,150);
    }
    font_text_center(CX,380,3,"ESQUERDA/DIREITA ESCOLHE   X CONFIRMA",220,225,255);
}'''
new='''static void draw_map_select(const App *a)
{
    int i; menu_bg(a->t); heading("SELECIONE A ARENA",26);
    for(i=0;i<NUM_MAPS;i++){
        float x=18+(i%3)*204.0f,y=92+(i/3)*142.0f;int active=(i==a->map_cur);
        panel(x,y,190,126,active?255:80,active?190:110,active?80:180);
        gfx_rect(x+14,y+76,162,15,35,42,65);
        gfx_rect(x+16,y+73,158,5,i==2?245:(i==4?90:130),i==2?100:190,i==2?40:225);
        if(i==0||i==3){gfx_rect(x+30,y+48,38,5,170,205,240);gfx_rect(x+122,y+48,38,5,170,205,240);}
        else if(i==1||i==4){gfx_rect(x+24,y+48,42,5,175,210,245);gfx_rect(x+124,y+48,42,5,175,210,245);gfx_rect(x+78,y+28,34,5,205,225,255);}
        else{gfx_rect(x+32,y+52,40,5,245,120,65);gfx_rect(x+116,y+52,40,5,245,120,65);gfx_rect(x+78,y+30,34,5,255,170,80);}
        font_text_center(x+95,y+98,2,MAP_NAMES[i],255,230,170);
        if(active)font_text_center(x+95,y+114,1,"SELECIONADO",120,255,150);
    }
    font_text_center(CX,390,2,"ESQUERDA/DIREITA ESCOLHE   X CONFIRMA",220,225,255);
}'''
patch('ui.c',old,new)
p=r/'tests'/'test_logic.c'
if p.exists():
 t=p.read_text().replace('g.p[0].x = 141.0f;   /* ponta esquerda da ilha: sem plataforma fina por cima */','g.p[0].x = 220.0f;   /* vao central da base: sem plataforma fina por cima */').replace('g.p[0].x = 200.0f; g.p[0].y = 276.0f;        /* embaixo da plataforma esquerda (y=230) */','g.p[0].x = 100.0f; g.p[0].y = 270.0f;          /* embaixo da plataforma esquerda (y=238) */').replace('g.p[0].y < 200','g.p[0].y < 210').replace('(230.0f - PLAYER_H)','(238.0f - PLAYER_H)').replace('(320.0f - PLAYER_H)','(314.0f - PLAYER_H)')
 p.write_text(t)
p=r/'tests'/'test_v025.c'
if p.exists():
 t=p.read_text().replace('g.map_id==0 && g.num_plat==4','g.map_id==0 && g.num_plat==6').replace('g.map_id==1 && g.plat[0].x==105','g.map_id==1 && g.plat[0].x==48').replace('g.map_id==2 && g.plat[0].x==125','g.map_id==2 && g.plat[0].x==56').replace('    game_set_map(&g,3); C(g.map_id==3 && g.num_plat==6,"Jardim Lunar tem seis plataformas");','    game_set_map(&g,3); C(g.map_id==3 && g.num_plat==6,"Jardim Lunar tem seis plataformas");\n    game_set_map(&g,4); C(g.map_id==4 && g.num_plat==7,"Arquipelago dos Ventos tem sete plataformas");\n    game_set_map(&g,5); C(g.map_id==5 && g.num_plat==8,"Bastiao das Nuvens tem oito plataformas");')
 p.write_text(t)
print('Arena 0.3.5 maps applied')
