from textwrap import dedent
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="GUERRILHA DO MUFASA",
    page_icon="🐍",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    dedent(
        """
        <style>
            .block-container {
                padding-top: 1rem;
                padding-bottom: 1rem;
                max-width: 820px;
            }
            #MainMenu, footer, header {
                visibility: hidden;
            }
        </style>
        """
    ),
    unsafe_allow_html=True,
)

STYLE_BLOCK = dedent(
    """
    <style>
      * {
        box-sizing: border-box;
        user-select: none;
        -webkit-user-select: none;
      }
      body {
        margin: 0;
        padding: 0;
        background: transparent;
        font-family: 'Segoe UI', Roboto, Arial, sans-serif;
        display: flex;
        flex-direction: column;
        align-items: center;
      }
      .game-box {
        position: relative;
        width: 100%;
        max-width: 780px;
        height: 520px;
        border-radius: 14px;
        overflow: hidden;
        background: #0b1120;
        box-shadow: 0 14px 36px rgba(0, 0, 0, 0.5);
        border: 2px solid #1e293b;
      }
      canvas {
        width: 100%;
        height: 100%;
        display: block;
        cursor: crosshair;
        outline: none;
        touch-action: none;
      }
      .hud {
        position: absolute;
        top: 12px;
        left: 14px;
        color: #f8fafc;
        font-size: 13.5px;
        font-weight: 700;
        background: rgba(15, 23, 42, 0.72);
        backdrop-filter: blur(4px);
        padding: 8px 12px;
        border-radius: 10px;
        pointer-events: none;
        line-height: 1.5;
        border: 1px solid rgba(148, 163, 184, 0.2);
      }
      .nitro-tag {
        color: #fde047;
        text-shadow: 0 0 8px rgba(250, 204, 21, 0.85);
      }
      .leaderboard {
        position: absolute;
        top: 12px;
        right: 14px;
        color: #e2e8f0;
        font-size: 12px;
        background: rgba(15, 23, 42, 0.72);
        backdrop-filter: blur(4px);
        padding: 8px 12px;
        border-radius: 10px;
        min-width: 145px;
        pointer-events: none;
        line-height: 1.5;
        border: 1px solid rgba(148, 163, 184, 0.2);
      }
      .leaderboard b {
        color: #38bdf8;
      }
      .overlay {
        position: absolute;
        inset: 0;
        background: rgba(2, 6, 23, 0.78);
        backdrop-filter: blur(4px);
        display: flex;
        align-items: center;
        justify-content: center;
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.22s ease;
        padding: 16px;
      }
      .overlay.show {
        opacity: 1;
        pointer-events: all;
      }
      .modal {
        background: #0f172a;
        color: #f8fafc;
        padding: 24px 22px;
        border-radius: 16px;
        text-align: center;
        width: 100%;
        max-width: 360px;
        border: 1px solid #334155;
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.6);
      }
      .modal h2 {
        margin: 0 0 8px;
        font-size: 23px;
        font-weight: 800;
        letter-spacing: 0.4px;
      }
      .menu-sub {
        margin: 0 0 16px;
        font-size: 13px;
        color: #94a3b8;
      }
      .menu-group {
        text-align: left;
        margin-bottom: 14px;
      }
      .menu-group label {
        display: block;
        font-size: 12px;
        font-weight: 700;
        color: #cbd5e1;
        margin-bottom: 6px;
      }
      .menu-group select {
        width: 100%;
        padding: 10px 12px;
        border-radius: 10px;
        border: 1px solid #475569;
        background: #1e293b;
        color: #f8fafc;
        font-size: 14px;
        font-weight: 600;
        cursor: pointer;
        outline: none;
      }
      .btn-primary {
        margin-top: 8px;
        width: 100%;
        padding: 12px 18px;
        border: none;
        border-radius: 10px;
        background: linear-gradient(135deg, #22c55e, #16a34a);
        color: #052e16;
        font-size: 16px;
        font-weight: 800;
        cursor: pointer;
        box-shadow: 0 4px 16px rgba(34, 197, 94, 0.35);
      }
      .btn-secondary {
        margin-top: 8px;
        width: 100%;
        padding: 10px 16px;
        border: 1px solid #475569;
        border-radius: 10px;
        background: #1e293b;
        color: #e2e8f0;
        font-size: 14px;
        font-weight: 700;
        cursor: pointer;
      }
      .over-title {
        color: #f87171 !important;
      }
      .modal p {
        margin: 6px 0;
        font-size: 15px;
      }
      .controls {
        margin-top: 10px;
        display: flex;
        gap: 10px;
        align-items: center;
        justify-content: center;
        flex-wrap: wrap;
      }
      .ctrl-btn {
        background: #1e293b;
        color: #f8fafc;
        border: 1px solid #334155;
        border-radius: 10px;
        padding: 10px 18px;
        font-size: 14.5px;
        font-weight: 700;
        cursor: pointer;
      }
      .ctrl-boost {
        background: linear-gradient(135deg, #facc15, #f59e0b);
        color: #111827;
        border-color: #eab308;
      }
      .hint {
        margin-top: 8px;
        font-size: 12.5px;
        color: #94a3b8;
        text-align: center;
      }
    </style>
    """
)

BODY_BLOCK = dedent(
    """
    <body>
      <div class="game-box">
        <canvas id="gameCanvas" tabindex="0"></canvas>
        <div class="hud">
          Tamanho: <span id="lenVal">0</span><br>
          Abates: <span id="killVal">0</span><br>
          Recorde: <span id="hiVal">0</span><br>
          <span id="nitroStatus"></span>
        </div>
        <div class="leaderboard" id="board"></div>

        <div class="overlay show" id="menuOverlay">
          <div class="modal">
            <h2>🐍 GUERRILHA DO MUFASA</h2>
            <p class="menu-sub">Configure sua cobra e o fundo antes de começar</p>
            <div class="menu-group">
              <label for="menuSnakeColor">🎨 Cor da Cobra</label>
              <select id="menuSnakeColor">
                <option value="lime">Verde Folha (Estilo 3D)</option>
                <option value="cyan">Ciano Neon</option>
                <option value="crimson">Carmesim</option>
                <option value="gold">Ouro</option>
                <option value="violet">Violeta</option>
                <option value="coral">Coral</option>
              </select>
            </div>
            <div class="menu-group">
              <label for="menuBgTheme">🌌 Cor de Fundo</label>
              <select id="menuBgTheme">
                <option value="abyss">Abismo Noturno (Azul Escuro)</option>
                <option value="obsidian">Obsidiana Profunda (Grafite)</option>
                <option value="forest">Mata Escura (Verde Profundo)</option>
                <option value="crimson_void">Nebulosa Rubi (Vinho Escuro)</option>
              </select>
            </div>
            <button type="button" class="btn-primary" id="startBtn">▶ Iniciar Partida</button>
          </div>
        </div>

        <div class="overlay" id="overOverlay">
          <div class="modal">
            <h2 class="over-title">Fim de Jogo</h2>
            <p>Tamanho final: <b id="finalLen">0</b></p>
            <p>Abates: <b id="finalKills">0</b></p>
            <p>Recorde: <b id="finalHi">0</b></p>
            <button type="button" class="btn-primary" id="restartBtn">↻ Jogar Novamente</button>
            <button type="button" class="btn-secondary" id="openMenuBtn">☰ Trocar Cores no Menu</button>
          </div>
        </div>
      </div>

      <div class="controls">
        <button type="button" class="ctrl-btn" id="btnLeft">↺ Esquerda (A / ←)</button>
        <button type="button" class="ctrl-btn ctrl-boost" id="btnBoost">⚡ Nitro (W / Espaço)</button>
        <button type="button" class="ctrl-btn" id="btnRight">↻ Direita (D / →)</button>
      </div>
      <div class="hint">
        Clique na arena para focar. Use <b>A/D</b> ou <b>←/→</b> para virar e <b>W/↑/Espaço</b> para <b>Nitro</b> (ou guie com o mouse).
      </div>
    """
)

SCRIPT_BLOCK = dedent(
    """
    <script>
    (() => {
      const canvas = document.getElementById("gameCanvas");
      const ctx = canvas.getContext("2d");
      const lenEl = document.getElementById("lenVal");
      const killEl = document.getElementById("killVal");
      const hiEl = document.getElementById("hiVal");
      const nitroEl = document.getElementById("nitroStatus");
      const boardEl = document.getElementById("board");

      const menuOverlay = document.getElementById("menuOverlay");
      const overOverlay = document.getElementById("overOverlay");
      const menuSnakeColor = document.getElementById("menuSnakeColor");
      const menuBgTheme = document.getElementById("menuBgTheme");
      const startBtn = document.getElementById("startBtn");
      const restartBtn = document.getElementById("restartBtn");
      const openMenuBtn = document.getElementById("openMenuBtn");

      const finalLenEl = document.getElementById("finalLen");
      const finalKillsEl = document.getElementById("finalKills");
      const finalHiEl = document.getElementById("finalHi");

      const WORLD_R = 1450;
      const STORAGE_KEY = "guerrilha_mufasa_3d_hi_v1";
      let highScore = Number(localStorage.getItem(STORAGE_KEY) || 0);
      hiEl.textContent = String(highScore);

      // Paletas inspiradas em cobrinha 3D low-poly com ventre/faixa clara e íris vibrante
      const PLAYER_PALETTES = {
        lime:    { main: "#84cc16", light: "#bef264", belly: "#eab308", dark: "#3f6212", iris: "#dc2626", glow: "rgba(190, 242, 100, 0.92)" },
        cyan:    { main: "#06b6d4", light: "#67e8f9", belly: "#bae6fd", dark: "#155e75", iris: "#2563eb", glow: "rgba(34, 211, 238, 0.92)" },
        crimson: { main: "#ef4444", light: "#fca5a5", belly: "#fde68a", dark: "#991b1b", iris: "#f59e0b", glow: "rgba(248, 113, 113, 0.92)" },
        gold:    { main: "#eab308", light: "#fef08a", belly: "#fef9c3", dark: "#854d0e", iris: "#dc2626", glow: "rgba(250, 204, 21, 0.95)" },
        violet:  { main: "#8b5cf6", light: "#c4b5fd", belly: "#f3e8ff", dark: "#5b21b6", iris: "#ec4899", glow: "rgba(167, 139, 250, 0.92)" },
        coral:   { main: "#f97316", light: "#fdba74", belly: "#ffedd5", dark: "#9a3412", iris: "#dc2626", glow: "rgba(251, 146, 60, 0.92)" },
      };

      const BG_THEMES = {
        abyss:        { bg: "#070d1a", grid: "rgba(56, 189, 248, 0.08)", ring: "#38bdf8" },
        obsidian:     { bg: "#0b0d10", grid: "rgba(148, 163, 184, 0.08)", ring: "#f87171" },
        forest:       { bg: "#071610", grid: "rgba(52, 211, 153, 0.08)", ring: "#34d399" },
        crimson_void: { bg: "#17070c", grid: "rgba(251, 113, 133, 0.08)", ring: "#fb7185" },
      };

      const BOT_COLORS = [
        { main: "#f43f5e", light: "#fda4af", belly: "#fecdd3", dark: "#9f1239", iris: "#facc15", glow: "rgba(251,113,133,0.75)" },
        { main: "#eab308", light: "#fef08a", belly: "#fef9c3", dark: "#854d0e", iris: "#ef4444", glow: "rgba(250,204,21,0.75)" },
        { main: "#a855f7", light: "#e9d5ff", belly: "#f3e8ff", dark: "#6b21a8", iris: "#38bdf8", glow: "rgba(192,132,252,0.75)" },
        { main: "#22c55e", light: "#86efac", belly: "#fde68a", dark: "#166534", iris: "#ef4444", glow: "rgba(74,222,128,0.75)" },
        { main: "#3b82f6", light: "#93c5fd", belly: "#dbeafe", dark: "#1e40af", iris: "#f59e0b", glow: "rgba(96,165,250,0.75)" },
        { main: "#ec4899", light: "#fbcfe8", belly: "#fce7f3", dark: "#9d174d", iris: "#38bdf8", glow: "rgba(244,114,182,0.75)" },
      ];
      const BOT_NAMES = ["Viper", "CobraX", "Neon", "Sly", "Nagini", "Zara", "Flash", "Kobra"];

      let selectedColor = "lime";
      let selectedBg = "abyss";

      let player = null;
      let bots = [];
      let foods = [];
      let sparks = [];
      let kills = 0;
      let inMenu = true;
      let gameOver = false;
      let camX = 0;
      let camY = 0;
      let tickCount = 0;

      const keys = { left: false, right: false, boost: false };
      let mouseActive = false;
      let mouseScreenX = 0;
      let mouseScreenY = 0;

      function resize() {
        canvas.width = canvas.clientWidth || 780;
        canvas.height = canvas.clientHeight || 520;
      }
      window.addEventListener("resize", resize);
      resize();

      function focusCanvas() {
        try { canvas.focus({ preventScroll: true }); } catch (_) { canvas.focus(); }
      }

      function makeSnake(x, y, angle, length, pal, name, isPlayer) {
        const segs = [];
        for (let i = 0; i < length; i++) {
          segs.push({ x: x - Math.cos(angle) * i * 5.5, y: y - Math.sin(angle) * i * 5.5 });
        }
        return {
          name,
          isPlayer,
          pal,
          angle,
          segs,
          radius: 11.5,
          score: 0,
          boost: false,
          aiTimer: 0,
        };
      }

      function spawnFood(x, y, value, color) {
        foods.push({
          x,
          y,
          value: value || 1,
          r: value > 1 ? 6.8 : 4.4,
          color: color || `hsl(${Math.floor(Math.random() * 360)}, 92%, 64%)`,
        });
      }

      function spawnRandomFoods(count) {
        for (let i = 0; i < count; i++) {
          const a = Math.random() * Math.PI * 2;
          const d = Math.sqrt(Math.random()) * (WORLD_R - 40);
          spawnFood(Math.cos(a) * d, Math.sin(a) * d, 1);
        }
      }

      function spawnBot(index) {
        const a = Math.random() * Math.PI * 2;
        const d = 240 + Math.random() * (WORLD_R - 340);
        const pal = BOT_COLORS[index % BOT_COLORS.length];
        const name = BOT_NAMES[index % BOT_NAMES.length];
        const len = 20 + Math.floor(Math.random() * 20);
        return makeSnake(Math.cos(a) * d, Math.sin(a) * d, Math.random() * Math.PI * 2, len, pal, name, false);
      }

      function startMatch() {
        selectedColor = menuSnakeColor.value;
        selectedBg = menuBgTheme.value;
        const pal = PLAYER_PALETTES[selectedColor] || PLAYER_PALETTES.lime;

        player = makeSnake(0, 0, 0, 26, pal, "Mufasa", true);
        bots = [];
        for (let i = 0; i < 8; i++) bots.push(spawnBot(i));
        foods = [];
        sparks = [];
        spawnRandomFoods(280);
        kills = 0;
        inMenu = false;
        gameOver = false;
        camX = 0;
        camY = 0;
        lenEl.textContent = "0";
        killEl.textContent = "0";
        nitroEl.textContent = "";
        menuOverlay.classList.remove("show");
        overOverlay.classList.remove("show");
        focusCanvas();
      }

      function showMenu() {
        inMenu = true;
        gameOver = false;
        overOverlay.classList.remove("show");
        menuOverlay.classList.add("show");
      }

      startBtn.addEventListener("click", startMatch);
      restartBtn.addEventListener("click", startMatch);
      openMenuBtn.addEventListener("click", showMenu);

      function setKey(e, down) {
        const k = (e.key || "").toLowerCase();
        const c = e.code || "";
        const left = k === "arrowleft" || c === "ArrowLeft" || k === "a" || c === "KeyA";
        const right = k === "arrowright" || c === "ArrowRight" || k === "d" || c === "KeyD";
        const boost = k === "arrowup" || c === "ArrowUp" || k === "w" || c === "KeyW" || k === " " || c === "Space";

        if (left || right || boost) {
          e.preventDefault();
          e.stopPropagation();
        }
        if (left) { keys.left = down; if (down) mouseActive = false; }
        if (right) { keys.right = down; if (down) mouseActive = false; }
        if (boost) keys.boost = down;
        if (down && (k === "enter" || k === " ")) {
          if (inMenu || gameOver) startMatch();
        }
      }

      function bindKeys(target) {
        if (!target) return;
        target.addEventListener("keydown", (e) => setKey(e, true), { capture: true, passive: false });
        target.addEventListener("keyup", (e) => setKey(e, false), { capture: true, passive: false });
      }
      bindKeys(window);
      bindKeys(document);
      bindKeys(canvas);
      try {
        if (window.parent && window.parent !== window) bindKeys(window.parent);
      } catch (_) {}

      canvas.addEventListener("pointerdown", () => {
        focusCanvas();
        if (!inMenu && !gameOver) keys.boost = true;
      });
      window.addEventListener("pointerup", () => {
        keys.boost = false;
      });
      canvas.addEventListener("mousemove", (e) => {
        const rect = canvas.getBoundingClientRect();
        mouseScreenX = e.clientX - rect.left;
        mouseScreenY = e.clientY - rect.top;
        mouseActive = true;
      });
      canvas.addEventListener("touchmove", (e) => {
        e.preventDefault();
        if (!e.touches.length) return;
        const rect = canvas.getBoundingClientRect();
        mouseScreenX = e.touches[0].clientX - rect.left;
        mouseScreenY = e.touches[0].clientY - rect.top;
        mouseActive = true;
      }, { passive: false });

      function bindHoldBtn(id, prop) {
        const el = document.getElementById(id);
        el.addEventListener("pointerdown", (e) => {
          e.preventDefault();
          focusCanvas();
          keys[prop] = true;
          if (prop === "left" || prop === "right") mouseActive = false;
        });
        const stop = () => { keys[prop] = false; };
        el.addEventListener("pointerup", stop);
        el.addEventListener("pointerleave", stop);
        el.addEventListener("pointercancel", stop);
      }
      bindHoldBtn("btnLeft", "left");
      bindHoldBtn("btnRight", "right");
      bindHoldBtn("btnBoost", "boost");

      function dropFoodFromSnake(s) {
        for (let i = 0; i < s.segs.length; i += 2) {
          const seg = s.segs[i];
          spawnFood(
            seg.x + (Math.random() - 0.5) * 14,
            seg.y + (Math.random() - 0.5) * 14,
            3,
            s.pal.light
          );
        }
      }

      function normalizeAngle(a) {
        while (a > Math.PI) a -= Math.PI * 2;
        while (a < -Math.PI) a += Math.PI * 2;
        return a;
      }

      function emitNitroSparks(s) {
        const tail = s.segs[s.segs.length - 1];
        if (!tail) return;
        for (let i = 0; i < 3; i++) {
          const spread = (Math.random() - 0.5) * 1.4;
          const spd = 1.2 + Math.random() * 2.4;
          const backAngle = s.angle + Math.PI + spread;
          sparks.push({
            x: tail.x + (Math.random() - 0.5) * s.radius,
            y: tail.y + (Math.random() - 0.5) * s.radius,
            vx: Math.cos(backAngle) * spd,
            vy: Math.sin(backAngle) * spd,
            life: 1,
            color: i % 2 === 0 ? "#fef08a" : s.pal.light,
          });
        }
      }

      function updateSnake(s, isBot) {
        if (s.isPlayer) {
          if (keys.left) s.angle -= 0.088;
          if (keys.right) s.angle += 0.088;
          if (mouseActive && !keys.left && !keys.right) {
            const cx = canvas.width / 2;
            const cy = canvas.height / 2;
            const desired = Math.atan2(mouseScreenY - cy, mouseScreenX - cx);
            const diff = normalizeAngle(desired - s.angle);
            s.angle += Math.max(-0.098, Math.min(0.098, diff));
          }
          s.boost = keys.boost && s.segs.length > 14;
          if (s.boost && tickCount % 4 === 0 && s.score > 0) {
            s.score = Math.max(0, s.score - 0.25);
          }
        } else if (isBot) {
          s.aiTimer -= 1;
          const head = s.segs[0];
          if (Math.hypot(head.x, head.y) > WORLD_R - 140) {
            s.angle += normalizeAngle(Math.atan2(-head.y, -head.x) - s.angle) * 0.08;
          } else if (s.aiTimer <= 0) {
            s.aiTimer = 25 + Math.floor(Math.random() * 45);
            let best = null;
            let bestD = 220;
            for (let i = 0; i < foods.length; i += 3) {
              const f = foods[i];
              const d = Math.hypot(f.x - head.x, f.y - head.y);
              if (d < bestD) { bestD = d; best = f; }
            }
            const target = best ? Math.atan2(best.y - head.y, best.x - head.x) : s.angle + (Math.random() - 0.5) * 1.6;
            s.angle += Math.max(-0.065, Math.min(0.065, normalizeAngle(target - s.angle)));
          }
          s.boost = false;
        }

        const speed = s.boost ? 4.7 : 2.75;
        const head = s.segs[0];
        const nx = head.x + Math.cos(s.angle) * speed;
        const ny = head.y + Math.sin(s.angle) * speed;

        s.segs.unshift({ x: nx, y: ny });

        const desiredSegs = Math.max(14, Math.floor(26 + s.score * 0.9));
        while (s.segs.length > desiredSegs) s.segs.pop();

        s.radius = Math.min(19, 11 + s.score * 0.035);

        if (s.boost) emitNitroSparks(s);

        for (let i = foods.length - 1; i >= 0; i--) {
          const f = foods[i];
          if (Math.hypot(nx - f.x, ny - f.y) < s.radius + f.r + 3) {
            s.score += f.value;
            foods.splice(i, 1);
          }
        }
      }

      function checkCollisions() {
        const all = [player, ...bots];
        const pHead = player.segs[0];

        if (Math.hypot(pHead.x, pHead.y) > WORLD_R) {
          endGame();
          return;
        }

        for (const b of bots) {
          for (let i = 2; i < b.segs.length; i += 2) {
            const seg = b.segs[i];
            if (Math.hypot(pHead.x - seg.x, pHead.y - seg.y) < player.radius + b.radius - 3) {
              endGame();
              return;
            }
          }
        }

        for (let bi = bots.length - 1; bi >= 0; bi--) {
          const b = bots[bi];
          const bh = b.segs[0];
          let dead = Math.hypot(bh.x, bh.y) > WORLD_R;
          let killedByPlayer = false;

          if (!dead) {
            for (let i = 2; i < player.segs.length; i += 2) {
              const seg = player.segs[i];
              if (Math.hypot(bh.x - seg.x, bh.y - seg.y) < b.radius + player.radius - 3) {
                dead = true;
                killedByPlayer = true;
                break;
              }
            }
          }
          if (!dead) {
            for (const other of all) {
              if (other === b || other === player) continue;
              for (let i = 2; i < other.segs.length; i += 3) {
                const seg = other.segs[i];
                if (Math.hypot(bh.x - seg.x, bh.y - seg.y) < b.radius + other.radius - 3) {
                  dead = true;
                  break;
                }
              }
              if (dead) break;
            }
          }

          if (dead) {
            dropFoodFromSnake(b);
            if (killedByPlayer) {
              kills += 1;
              player.score += 12;
            }
            bots.splice(bi, 1);
            bots.push(spawnBot(Math.floor(Math.random() * 100)));
          }
        }
      }

      function endGame() {
        gameOver = true;
        dropFoodFromSnake(player);
        const finalScore = Math.floor(player.score);
        if (finalScore > highScore) {
          highScore = finalScore;
          localStorage.setItem(STORAGE_KEY, String(highScore));
        }
        hiEl.textContent = String(highScore);
        finalLenEl.textContent = String(finalScore);
        finalKillsEl.textContent = String(kills);
        finalHiEl.textContent = String(highScore);
        nitroEl.textContent = "";
        overOverlay.classList.add("show");
      }

      function updateSparks() {
        for (let i = sparks.length - 1; i >= 0; i--) {
          const sp = sparks[i];
          sp.x += sp.vx;
          sp.y += sp.vy;
          sp.life -= 0.045;
          if (sp.life <= 0) sparks.splice(i, 1);
        }
      }

      // Cobra proporcional inspirada na referência 3D low-poly:
      // cabeça bem definida com olhos grandes e brilho, pescoço suave e corpo que afina até a cauda
      function drawSnake(s) {
        if (!s || !s.segs.length) return;
        ctx.save();
        ctx.lineCap = "round";
        ctx.lineJoin = "round";

        if (s.boost) {
          ctx.shadowColor = s.pal.glow;
          ctx.shadowBlur = 24;
        }

        const total = s.segs.length;

        // Corpo com proporção equilibrada (pescoço ~0.78x da cabeça, afinando até ~0.34x na cauda)
        for (let i = total - 1; i >= 1; i--) {
          const p1 = s.segs[i];
          const p2 = s.segs[i - 1];
          const t = i / Math.max(1, total - 1);
          const neckDip = i < 4 ? 0.88 - i * 0.025 : 0.78;
          const taper = i < 4 ? neckDip : Math.max(0.34, neckDip * (1 - ((i - 3) / Math.max(1, total - 3)) * 0.56));
          const w = s.radius * 2 * taper;

          // Sombra / contorno facetado sutil
          ctx.strokeStyle = s.pal.dark;
          ctx.lineWidth = w + 2.4;
          ctx.beginPath();
          ctx.moveTo(p1.x, p1.y);
          ctx.lineTo(p2.x, p2.y);
          ctx.stroke();

          // Face principal da cobra
          ctx.strokeStyle = s.boost ? s.pal.light : (i % 2 === 0 ? s.pal.main : s.pal.light);
          ctx.lineWidth = w;
          ctx.beginPath();
          ctx.moveTo(p1.x, p1.y);
          ctx.lineTo(p2.x, p2.y);
          ctx.stroke();

          // Faixa/ventre claro ao longo do corpo (lembrando o detalhe dourado/claro da foto)
          if (w > 6) {
            ctx.strokeStyle = s.boost ? "#ffffff" : s.pal.belly;
            ctx.globalAlpha = s.boost ? 0.85 : 0.65;
            ctx.lineWidth = w * 0.36;
            ctx.beginPath();
            ctx.moveTo(p1.x, p1.y);
            ctx.lineTo(p2.x, p2.y);
            ctx.stroke();
            ctx.globalAlpha = 1;
          }
        }

        // Ponta da cauda
        const tail = s.segs[total - 1];
        ctx.fillStyle = s.pal.main;
        ctx.beginPath();
        ctx.arc(tail.x, tail.y, s.radius * 0.34, 0, Math.PI * 2);
        ctx.fill();

        // Cabeça proporcional com facetas suaves, focinho e olhos expressivos
        const h = s.segs[0];
        const pulse = s.boost ? 1 + Math.sin(tickCount * 0.45) * 0.07 : 1;
        const hr = s.radius * 1.18 * pulse;

        ctx.save();
        ctx.translate(h.x, h.y);
        ctx.rotate(s.angle);

        // Base facetada da cabeça (hexágono arredondado low-poly)
        ctx.fillStyle = s.boost ? "#ffffff" : s.pal.main;
        ctx.strokeStyle = s.pal.dark;
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(hr * 1.18, 0);
        ctx.lineTo(hr * 0.55, -hr * 0.78);
        ctx.lineTo(-hr * 0.45, -hr * 0.92);
        ctx.lineTo(-hr * 0.92, -hr * 0.48);
        ctx.lineTo(-hr * 0.92, hr * 0.48);
        ctx.lineTo(-hr * 0.45, hr * 0.92);
        ctx.lineTo(hr * 0.55, hr * 0.78);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Faceta superior iluminada (efeito 3D)
        ctx.fillStyle = s.boost ? "#fef9c3" : s.pal.light;
        ctx.globalAlpha = 0.55;
        ctx.beginPath();
        ctx.moveTo(hr * 0.95, 0);
        ctx.lineTo(hr * 0.45, -hr * 0.68);
        ctx.lineTo(-hr * 0.35, -hr * 0.75);
        ctx.lineTo(-hr * 0.1, 0);
        ctx.closePath();
        ctx.fill();
        ctx.globalAlpha = 1;

        // Narinas no focinho
        ctx.fillStyle = s.pal.dark;
        ctx.beginPath();
        ctx.arc(hr * 0.86, -hr * 0.2, hr * 0.08, 0, Math.PI * 2);
        ctx.arc(hr * 0.86, hr * 0.2, hr * 0.08, 0, Math.PI * 2);
        ctx.fill();

        // Olhos grandes com íris colorida e reflexo branco (inspirados na foto)
        for (const side of [-1, 1]) {
          const ex = hr * 0.25;
          const ey = side * hr * 0.58;
          const er = hr * 0.42;

          // Esclera branca
          ctx.fillStyle = "#ffffff";
          ctx.beginPath();
          ctx.arc(ex, ey, er, 0, Math.PI * 2);
          ctx.fill();

          // Íris colorida
          ctx.fillStyle = s.pal.iris;
          ctx.beginPath();
          ctx.arc(ex + er * 0.22, ey + side * er * 0.08, er * 0.64, 0, Math.PI * 2);
          ctx.fill();

          // Pupila escura
          ctx.fillStyle = "#0f172a";
          ctx.beginPath();
          ctx.arc(ex + er * 0.34, ey + side * er * 0.1, er * 0.34, 0, Math.PI * 2);
          ctx.fill();

          // Ponto de brilho branco
          ctx.fillStyle = "#ffffff";
          ctx.beginPath();
          ctx.arc(ex + er * 0.06, ey - er * 0.28, er * 0.22, 0, Math.PI * 2);
          ctx.fill();
        }

        ctx.restore();
        ctx.restore();
      }

      function drawWorld() {
        const theme = BG_THEMES[selectedBg] || BG_THEMES.abyss;
        ctx.fillStyle = theme.bg;
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        ctx.save();
        ctx.translate(canvas.width / 2 - camX, canvas.height / 2 - camY);

        const step = 60;
        const startX = Math.floor((camX - canvas.width / 2) / step) * step;
        const startY = Math.floor((camY - canvas.height / 2) / step) * step;
        ctx.strokeStyle = theme.grid;
        ctx.lineWidth = 1;
        for (let x = startX; x < camX + canvas.width / 2 + step; x += step) {
          ctx.beginPath(); ctx.moveTo(x, camY - canvas.height / 2); ctx.lineTo(x, camY + canvas.height / 2); ctx.stroke();
        }
        for (let y = startY; y < camY + canvas.height / 2 + step; y += step) {
          ctx.beginPath(); ctx.moveTo(camX - canvas.width / 2, y); ctx.lineTo(camX + canvas.width / 2, y); ctx.stroke();
        }

        ctx.strokeStyle = theme.ring;
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.arc(0, 0, WORLD_R, 0, Math.PI * 2);
        ctx.stroke();

        for (const f of foods) {
          ctx.fillStyle = f.color;
          ctx.globalAlpha = 0.28;
          ctx.beginPath();
          ctx.arc(f.x, f.y, f.r * 2.1, 0, Math.PI * 2);
          ctx.fill();

          ctx.globalAlpha = 1;
          ctx.beginPath();
          ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
          ctx.fill();
        }

        for (const sp of sparks) {
          ctx.save();
          ctx.globalAlpha = Math.max(0, sp.life);
          ctx.fillStyle = sp.color;
          ctx.shadowColor = sp.color;
          ctx.shadowBlur = 12;
          ctx.beginPath();
          ctx.arc(sp.x, sp.y, 4.2 * sp.life + 1, 0, Math.PI * 2);
          ctx.fill();
          ctx.restore();
        }

        for (const b of bots) drawSnake(b);
        if (player && !gameOver) drawSnake(player);

        ctx.restore();
      }

      function updateHud() {
        const sc = Math.floor(player.score);
        lenEl.textContent = String(sc);
        killEl.textContent = String(kills);
        nitroEl.innerHTML = player.boost ? '<span class="nitro-tag">⚡ NITRO ATIVO</span>' : "";
        if (sc > highScore) {
          highScore = sc;
          hiEl.textContent = String(highScore);
        }

        const list = [player, ...bots]
          .slice()
          .sort((a, b) => b.score - a.score)
          .slice(0, 5);
        boardEl.innerHTML =
          "<div><b>Ranking</b></div>" +
          list
            .map((s, i) => `<div>${i + 1}. ${s.name}: ${Math.floor(s.score)}</div>`)
            .join("");
      }

      function loop() {
        tickCount += 1;
        if (!inMenu && !gameOver && player) {
          updateSnake(player, false);
          for (const b of bots) updateSnake(b, true);
          checkCollisions();
          updateSparks();
          if (foods.length < 240) spawnRandomFoods(24);
          camX += (player.segs[0].x - camX) * 0.14;
          camY += (player.segs[0].y - camY) * 0.14;
          updateHud();
        }
        drawWorld();
        requestAnimationFrame(loop);
      }

      requestAnimationFrame(loop);
    })();
    </script>
    </body>
    """
)

FULL_HTML = (
    "<!DOCTYPE html><html lang='pt-BR'><head><meta charset='UTF-8'/>"
    "<meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no'/>"
    + STYLE_BLOCK
    + BODY_BLOCK
    + SCRIPT_BLOCK
    + "</html>"
)

components.html(FULL_HTML, height=640, scrolling=False)
