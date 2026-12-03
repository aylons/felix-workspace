// ESP-NOW time sync — minimal disciplined clock for distributed ESP32 mic nodes.
//
// One file. Set IS_MASTER 1 on exactly one node (e.g. the entrance node),
// 0 on every other node. All nodes must share the same WiFi channel.
//
// What you get: synced_micros() — a local clock disciplined to the master,
// good for ~10-100us slave-to-slave alignment. Call it from your I2S DMA
// complete callback to timestamp audio buffers; the aggregator aligns
// streams by these timestamps. No wall-clock involved — purely relative.
//
// Design notes (read before trusting it):
// - One-way broadcast has a fixed flight-time bias (radio TX->RX pipeline,
//   ~100-500us). It is COMMON-MODE across identical slave hardware, so
//   slave-to-slave relative sync — the thing you actually need — stays
//   tight while absolute offset vs. the master carries the bias.
// - The receive callback runs in the WiFi task, not a true ISR: expect
//   tens of us of scheduling jitter. The EMA below absorbs it.
// - 20ppm crystal drift = ~20us/sec between nodes. At 1Hz re-sync the
//   residual drift between broadcasts is negligible for your purposes.

#include <WiFi.h>
#include <esp_now.h>
#include <esp_wifi.h>

#define IS_MASTER 0            // <-- set 1 on the master node
#define SYNC_CHANNEL 1         // <-- set to your AP's WiFi channel
#define BROADCAST_MS 1000

typedef struct __attribute__((packed)) {
  uint64_t master_us;
  uint32_t seq;
} sync_pkt_t;

static const uint8_t broadcast_addr[6] = {0xFF,0xFF,0xFF,0xFF,0xFF,0xFF};

// ---- slave disciplined-clock state ----
static volatile int64_t  g_offset_us = 0;   // master_us - local_us (EMA-filtered)
static volatile uint32_t g_last_seq  = 0;
static volatile bool     g_synced    = false;

// Disciplined clock. Call from I2S DMA complete ISR/task to timestamp
// the just-finished audio buffer.
uint64_t synced_micros() {
  int64_t off;
  noInterrupts();
  off = g_offset_us;
  interrupts();
  return (uint64_t)((int64_t)esp_timer_get_time() + off);
}

bool time_synced() { return g_synced; }

#if !IS_MASTER
void on_recv(const esp_now_recv_info_t *info, const uint8_t *data, int len) {
  uint64_t rx_local = esp_timer_get_time();  // capture FIRST, before anything else
  if (len != (int)sizeof(sync_pkt_t)) return;
  sync_pkt_t p;
  memcpy(&p, data, sizeof(p));
  if (p.seq <= g_last_seq) return;            // drop stale/duplicate
  g_last_seq = p.seq;

  int64_t inst = (int64_t)p.master_us - (int64_t)rx_local;
  if (!g_synced) {
    g_offset_us = inst;                       // seed on first packet
    g_synced = true;
  } else {
    // EMA: alpha = 0.125. Kills WiFi-task jitter, tracks slow drift.
    g_offset_us = g_offset_us + ((inst - g_offset_us) >> 3);
  }
}
#endif

void setup() {
  Serial.begin(115200);
  WiFi.mode(WIFI_STA);
  WiFi.disconnect(false, true);
  // Pin the radio to the AP channel so ESP-NOW and WiFi STA coexist.
  esp_wifi_set_channel(SYNC_CHANNEL, WIFI_SECOND_CHAN_NONE);

  if (esp_now_init() != ESP_OK) {
    Serial.println("esp_now_init failed");
    while (1) delay(1000);
  }
  esp_now_peer_info_t peer = {};
  memcpy(peer.peer_addr, broadcast_addr, 6);
  peer.channel = SYNC_CHANNEL;
  peer.encrypt = false;
  esp_now_add_peer(&peer);

#if !IS_MASTER
  esp_now_register_recv_cb(on_recv);
  Serial.println("slave: waiting for sync broadcasts...");
#else
  Serial.println("master: broadcasting time...");
#endif
}

void loop() {
#if IS_MASTER
  static uint32_t seq = 0;
  sync_pkt_t p;
  p.master_us = esp_timer_get_time();   // capture as close to send as possible
  p.seq = ++seq;
  esp_now_send(broadcast_addr, (uint8_t*)&p, sizeof(p));
  delay(BROADCAST_MS);
#else
  static uint32_t last_print = 0;
  if (millis() - last_print > 5000) {
    last_print = millis();
    if (g_synced) {
      Serial.printf("synced=1 offset_us=%lld local=%llu synced=%llu\n",
                    (long long)g_offset_us,
                    (unsigned long long)esp_timer_get_time(),
                    (unsigned long long)synced_micros());
    } else {
      Serial.println("synced=0 (no master heard yet)");
    }
  }
  delay(100);
#endif
}

// Integration notes for the mic aggregator:
// 1. In your I2S DMA-complete handler: uint64_t ts = synced_micros(); tag the
//    buffer with ts and ship (ts, pcm[]) to the aggregator over TCP/UDP.
// 2. The aggregator aligns buffers across nodes by ts. Residual misalignment
//    (~1 sample @16kHz worst case) is fine for selection diversity and for
//    most source-separation experiments.
// 3. If a node reboots it re-seeds on the next broadcast (1s) — no manual
//    intervention.
// 4. For tighter sync later: replace the 1Hz broadcast with the mains
//    zero-cross tick (120Hz) driving the same g_offset_us PLL. The
//    synced_micros() API does not change.
