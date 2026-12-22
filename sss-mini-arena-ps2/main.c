/* SSS Games - Mini Arena PS2 0.1
 * Standalone 2D survival homebrew for PlayStation 2.
 * Renderer: gsKit. Input: PS2SDK libpad.
 */
#include <kernel.h>
#include <tamtypes.h>
#include <libpad.h>
#include <gsKit.h>
#include <dmaKit.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

#define MAX_ENEMIES 5
#define PLAYER_SIZE 18.0f
#define ENEMY_SIZE 16.0f
#define ATTACK_RANGE 54.0f

static unsigned char pad_buffer[256] __attribute__((aligned(64)));
static GSGLOBAL *gs;
static float player_x, player_y;
static int player_hp, score, game_state;
static int attack_timer, invuln_timer;
static float enemy_x[MAX_ENEMIES], enemy_y[MAX_ENEMIES];
static int enemy_alive[MAX_ENEMIES], enemy_respawn[MAX_ENEMIES];
static int frame_count;

static u64 color(u8 r, u8 g, u8 b) {
    return GS_SETREG_RGBAQ(r, g, b, 0x80, 0x00);
}

static void rect(float x, float y, float w, float h, u64 rgba) {
    gsKit_prim_sprite(gs, x, y, x + w, y + h, 2, rgba);
}

static void pad_startup(void) {
    padInit(0);
    padPortOpen(0, 0, pad_buffer);
    padSetMainMode(0, 0, PAD_MMODE_DUALSHOCK, PAD_MMODE_LOCK);
}

static u32 read_buttons(struct padButtonStatus *status) {
    int state = padGetState(0, 0);
    if (state != PAD_STATE_STABLE && state != PAD_STATE_FINDCTP1) return 0;
    if (padRead(0, 0, status) == 0) return 0;
    return (u32)(0xffff ^ status->btns);
}

static void spawn_enemy(int i) {
    int edge = (i + score + frame_count / 90) & 3;
    float w = (float)gs->Width, h = (float)gs->Height;
    if (edge == 0) { enemy_x[i] = 24.0f; enemy_y[i] = 40.0f + (float)((i * 67) % (int)(h - 80.0f)); }
    if (edge == 1) { enemy_x[i] = w - 40.0f; enemy_y[i] = 40.0f + (float)((i * 53) % (int)(h - 80.0f)); }
    if (edge == 2) { enemy_x[i] = 40.0f + (float)((i * 89) % (int)(w - 80.0f)); enemy_y[i] = 35.0f; }
    if (edge == 3) { enemy_x[i] = 40.0f + (float)((i * 71) % (int)(w - 80.0f)); enemy_y[i] = h - 55.0f; }
    enemy_alive[i] = 1;
    enemy_respawn[i] = 0;
}

static void reset_game(void) {
    player_x = (float)gs->Width * 0.5f - PLAYER_SIZE * 0.5f;
    player_y = (float)gs->Height * 0.5f - PLAYER_SIZE * 0.5f;
    player_hp = 5; score = 0; attack_timer = 0; invuln_timer = 0; frame_count = 0;
    for (int i = 0; i < MAX_ENEMIES; ++i) {
        enemy_alive[i] = 0;
        enemy_respawn[i] = i * 45;
    }
    game_state = 1;
}

static void draw_arena(void) {
    float w = (float)gs->Width, h = (float)gs->Height;
    rect(0, 0, w, h, color(9, 13, 25));
    for (int x = 24; x < (int)w; x += 32) rect((float)x, 28, 1, h - 56, color(18, 27, 43));
    for (int y = 28; y < (int)h; y += 32) rect(12, (float)y, w - 24, 1, color(18, 27, 43));
    rect(10, 26, w - 20, 2, color(42, 70, 96));
    rect(10, h - 28, w - 20, 2, color(42, 70, 96));
    rect(10, 26, 2, h - 52, color(42, 70, 96));
    rect(w - 12, 26, 2, h - 52, color(42, 70, 96));
}

static void draw_hud(void) {
    rect(0, 0, (float)gs->Width, 24, color(5, 7, 14));
    rect(12, 8, 104, 8, color(55, 25, 32));
    rect(12, 8, (float)(player_hp * 20), 8, color(70, 220, 120));
    int blocks = score / 5;
    if (blocks > 30) blocks = 30;
    for (int i = 0; i < blocks; ++i) rect((float)(145 + i * 7), 8, 4, 8, color(255, 194, 65));
}

static void draw_title(void) {
    float cx = (float)gs->Width * 0.5f, cy = (float)gs->Height * 0.5f;
    draw_arena();
    rect(cx - 112, cy - 65, 224, 5, color(50, 190, 235));
    rect(cx - 92, cy - 48, 184, 20, color(20, 43, 66));
    rect(cx - 70, cy - 15, 140, 5, color(235, 240, 250));
    rect(cx - 82, cy + 18, 164, 5, color(255, 194, 65));
    rect(cx - 45, cy + 48, 90, 4, color(50, 190, 235));
    if ((frame_count / 25) & 1) rect(cx - 5, cy + 78, 10, 8, color(255, 255, 255));
}

static void update_game(u32 buttons, struct padButtonStatus *status) {
    const float speed = 3.0f;
    float w = (float)gs->Width, h = (float)gs->Height;
    float dx = 0.0f, dy = 0.0f;
    if (buttons & PAD_LEFT) dx -= speed;
    if (buttons & PAD_RIGHT) dx += speed;
    if (buttons & PAD_UP) dy -= speed;
    if (buttons & PAD_DOWN) dy += speed;
    if (status->ljoy_h < 105) dx -= speed;
    if (status->ljoy_h > 150) dx += speed;
    if (status->ljoy_v < 105) dy -= speed;
    if (status->ljoy_v > 150) dy += speed;
    player_x += dx; player_y += dy;
    if (player_x < 14.0f) player_x = 14.0f;
    if (player_y < 30.0f) player_y = 30.0f;
    if (player_x > w - PLAYER_SIZE - 14.0f) player_x = w - PLAYER_SIZE - 14.0f;
    if (player_y > h - PLAYER_SIZE - 32.0f) player_y = h - PLAYER_SIZE - 32.0f;
    if (attack_timer > 0) --attack_timer;
    if (invuln_timer > 0) --invuln_timer;
    if ((buttons & PAD_CROSS) && attack_timer == 0) attack_timer = 18;

    for (int i = 0; i < MAX_ENEMIES; ++i) {
        if (!enemy_alive[i]) {
            if (enemy_respawn[i] > 0) --enemy_respawn[i];
            else spawn_enemy(i);
            continue;
        }
        float ex = player_x - enemy_x[i], ey = player_y - enemy_y[i];
        float dist2 = ex * ex + ey * ey;
        if (dist2 > 1.0f) {
            float step = 0.85f + (score > 20 ? 0.25f : 0.0f);
            float inv = 1.0f / sqrtf(dist2);
            enemy_x[i] += ex * inv * step;
            enemy_y[i] += ey * inv * step;
        }
        if (attack_timer > 10 && dist2 < ATTACK_RANGE * ATTACK_RANGE) {
            enemy_alive[i] = 0; enemy_respawn[i] = 75; score += 5;
        } else if (dist2 < 420.0f && invuln_timer == 0) {
            --player_hp; invuln_timer = 65;
            if (player_hp <= 0) game_state = 2;
        }
    }
}

static void draw_game(void) {
    draw_arena(); draw_hud();
    for (int i = 0; i < MAX_ENEMIES; ++i) if (enemy_alive[i]) {
        rect(enemy_x[i] - 2, enemy_y[i] - 2, ENEMY_SIZE + 4, ENEMY_SIZE + 4, color(80, 22, 34));
        rect(enemy_x[i], enemy_y[i], ENEMY_SIZE, ENEMY_SIZE, color(235, 70, 75));
    }
    if (attack_timer > 0) rect(player_x - 18, player_y - 18, PLAYER_SIZE + 36, PLAYER_SIZE + 36, color(28, 115, 170));
    if (invuln_timer == 0 || (invuln_timer / 5) % 2 == 0) rect(player_x, player_y, PLAYER_SIZE, PLAYER_SIZE, color(55, 205, 245));
}

static void draw_gameover(void) {
    float cx = (float)gs->Width * 0.5f, cy = (float)gs->Height * 0.5f;
    draw_arena(); draw_hud();
    rect(cx - 100, cy - 30, 200, 8, color(190, 45, 55));
    rect(cx - 72, cy - 8, 144, 5, color(245, 245, 245));
    rect(cx - 85, cy + 22, 170, 5, color(255, 194, 65));
    if ((frame_count / 25) & 1) rect(cx - 5, cy + 52, 10, 8, color(255, 255, 255));
}

int main(int argc, char **argv) {
    (void)argc; (void)argv;
    gs = gsKit_init_global();
    if (!gs) return 1;
    dmaKit_init(D_CTRL_RELE_OFF, D_CTRL_MFD_OFF, D_CTRL_STS_UNSPEC, D_CTRL_STD_OFF, D_CTRL_RCYC_8, 1 << DMA_CHANNEL_GIF);
    dmaKit_chan_init(DMA_CHANNEL_GIF);
    gsKit_init_screen(gs);
    gsKit_mode_switch(gs, GS_PERSISTENT);
    gsKit_set_test(gs, GS_ZTEST_OFF);
    pad_startup();
    game_state = 0; frame_count = 0;

    for (;;) {
        struct padButtonStatus status;
        memset(&status, 0, sizeof(status));
        u32 buttons = read_buttons(&status);
        ++frame_count;
        if (game_state == 0) { if (buttons & PAD_START) reset_game(); }
        else if (game_state == 1) update_game(buttons, &status);
        else if (game_state == 2) { if (buttons & PAD_START) game_state = 0; }

        if (game_state == 0) draw_title();
        else if (game_state == 1) draw_game();
        else draw_gameover();
        gsKit_queue_exec(gs);
        gsKit_sync_flip(gs);
    }
    return 0;
}
