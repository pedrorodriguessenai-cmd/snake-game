from textwrap import dedent
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Slither.io - Streamlit",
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
        background: #0d1117;
        box-shadow: 0 14px 34px rgba(0, 0, 0, 0.45);
        border: 2px solid #1f2937;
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
        font-size: 14px;
        font-weight: 700;
        background: rgba(15, 23, 42, 0.65);
        padding: 8px 12px;
        border-radius: 10px;
        pointer-events: none;
        line-height: 1.5;
      }
      .leaderboard {
        position: absolute;
        top: 12px;
        right: 14px;
        color: #e2e8f0;
        font-size: 12px;
        background: rgba(15, 23, 42, 0.65);
        padding: 8px 12px;
        border-radius: 10px;
        min-width: 140px;
        pointer-events: none;
        line-height: 1.5;
      }
      .leaderboard b {
        color: #38bdf8;
      }
      .overlay {
        position: absolute;
        inset: 0;
        background: rgba(2, 6, 23, 0.72);
        display: flex;
        align-items: center;
        justify-content: center;
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.2s ease;
      }
      .overlay.show {
        opacity: 1;
        pointer-events: all;
      }
      .modal {
        background: #1e293b;
        color: #f8fafc;
        padding: 26px 24px;
        border-radius: 14px;
        text-align: center;
        width: 90%;
        max-width: 300px;
        border: 2px solid #334155;
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.5);
      }
      .modal h2 {
        margin: 0 0 10px;
        font-size: 26px;
        color: #f87171;
      }
      .modal p {
        margin: 6px 0;
        font-size: 15px;
      }
      .btn-restart {
        margin-top: 16px;
        width: 100%;
        padding: 12px 18px;
        border: none;
        border-radius: 10px;
        background: #22c55e;
        color: #052e16;
        font-size: 16px;
        font-weight: 800;
        cursor: pointer;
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
        font-size: 15px;
        font-weight: 700;
        cursor: pointer;
      }
      .ctrl-btn:active {
        background: #334155;
      }
      .ctrl-boost {
        background: #f59e0b;
        color: #111827;
        border-color: #d97706;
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
          Recorde: <span id="hiVal">0</span>
        </div>
        <div class="leaderboard" id="board"></div>
        <div class="overlay" id="overOverlay">
          <div class="modal">
            <h2>Fim de Jogo</h2>
            <p>Tamanho final: <b id="finalLen">0</b></p>
            <p>Abates: <b id="finalKills">0</b></p>
            <p>Recorde: <b id="finalHi">0</b></p>
            <button class="btn-restart" id="restartBtn">↻ Jogar Novamente</button>
          </div>
        </div>
      </div>

      <div class="controls">
        <button type="button" class="ctrl-btn" id="btnLeft">↺ Esquerda (A / ←)</button>
        <button type="button" class="ctrl-btn ctrl-boost" id="btnBoost">⚡ Turbo (W / Espaço)</button>
        <button type="button" class="ctrl-btn" id="btnRight">↻ Direita (D / →)</button>
      </div>
      <div class="hint">
        Clique na arena para focar o teclado. Use <b>A/D</b> ou <b>←/→</b> para virar e <b>W/↑/Espaço</b> para turbo (ou guie com o mouse).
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
      const boardEl = document.getElementById("board");
      const overlay = document.getElementById("overOverlay");
      const finalLenEl = document.getElementById("finalLen");
      const finalKillsEl = document.getElementById("finalKills");
      const finalHiEl = document.getElementById("finalHi");
      const restartBtn = document.getElementById("restartBtn");

      const WORLD_R = 1400;
      const STORAGE_KEY = "slither_streamlit_hi_v1";
      let highScore = Number(localStorage.getItem(STORAGE_KEY) || 0);
      hiEl.textContent = String(highScore);

      const BOT_COLORS = [
        ["#ef4444", "#fca5a5"],
        ["#f59e0b", "#fde68a"],
        ["#a855f7", "#e9d5ff"],
        ["#ec4899", "#fbcfe8"],
        ["#06b6d4", "#a5f3fc"],
        ["#10b981", "#a7f3d0"],
      ];
      const BOT_NAMES = ["Viper", "CobraX", "Neon", "Sly", "Nagini", "Zara", "Flash", "Kobra"];

      let player = null;
      let bots = [];
      let foods = [];
      let kills = 0;
      let gameOver = false;
      let camX = 0;
      let camY = 0;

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

      function makeSnake(x, y, angle, length, colors, name, isPlayer) {
        const segs = [];
        for (let i = 0; i < length; i++) {
          segs.push({ x: x - Math.cos(angle) * i * 6, y: y - Math.sin(angle) * i * 6 });
        }
        return {
          name,
          isPlayer,
          color: colors[0],
          light: colors[1],
          angle,
          targetAngle: angle,
          segs,
          radius: 10,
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
          r: value > 1 ? 6.5 : 4.2,
          color: color || `hsl(${Math.floor(Math.random() * 360)}, 90%, 62%)`,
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
        const d = 220 + Math.random() * (WORLD_R - 320);
        const col = BOT_COLORS[index % BOT_COLORS.length];
        const name = BOT_NAMES[index % BOT_NAMES.length];
        const len = 18 + Math.floor(Math.random() * 20);
        return makeSnake(Math.cos(a) * d, Math.sin(a) * d, Math.random() * Math.PI * 2, len, col, name, false);
      }

      function initGame() {
        player = makeSnake(0, 0, 0, 22, ["#38bdf8", "#bae6fd"], "Você", true);
        bots = [];
        for (let i = 0; i < 8; i++) bots.push(spawnBot(i));
        foods = [];
        spawnRandomFoods(260);
        kills = 0;
        gameOver = false;
        camX = 0;
        camY = 0;
        lenEl.textContent = "0";
        killEl.textContent = "0";
        overlay.classList.remove("show");
        focusCanvas();
      }

      // Controles de teclado em múltiplos alvos para funcionar no iframe do Streamlit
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
        if (down && (k === "enter" || k === " ") && gameOver) initGame();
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
        keys.boost = true;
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

      restartBtn.addEventListener("click", initGame);

      function dropFoodFromSnake(s) {
        for (let i = 0; i < s.segs.length; i += 2) {
          const seg = s.segs[i];
          spawnFood(
            seg.x + (Math.random() - 0.5) * 14,
            seg.y + (Math.random() - 0.5) * 14,
            3,
            s.color
          );
        }
      }

      function normalizeAngle(a) {
        while (a > Math.PI) a -= Math.PI * 2;
        while (a < -Math.PI) a += Math.PI * 2;
        return a;
      }

      function updateSnake(s, isBot) {
        if (s.isPlayer) {
          if (keys.left) s.angle -= 0.085;
          if (keys.right) s.angle += 0.085;
          if (mouseActive && !keys.left && !keys.right) {
            const cx = canvas.width / 2;
            const cy = canvas.height / 2;
            const desired = Math.atan2(mouseScreenY - cy, mouseScreenX - cx);
            const diff = normalizeAngle(desired - s.angle);
            s.angle += Math.max(-0.095, Math.min(0.095, diff));
          }
          s.boost = keys.boost && s.segs.length > 14;
        } else if (isBot) {
          s.aiTimer -= 1;
          const head = s.segs[0];
          const distCenter = Math.hypot(head.x, head.y);
          if (distCenter > WORLD_R - 140) {
            s.targetAngle = Math.atan2(-head.y, -head.x);
          } else if (s.aiTimer <= 0) {
            s.aiTimer = 25 + Math.floor(Math.random() * 45);
            let bestFood = null;
            let bestD = 220;
            for (let i = 0; i < foods.length; i += 3) {
              const f = foods[i];
              const d = Math.hypot(f.x - head.x, f.y - head.y);
              if (d < bestD) { bestD = d; bestFood = f; }
            }
            if (bestFood) s.targetAngle = Math.atan2(bestFood.y - head.y, bestFood.x - head.x);
            else s.targetAngle = s.angle + (Math.random() - 0.5) * 1.6;
          }
          const diff = normalizeAngle(s.targetAngle - s.angle);
          s.angle += Math.max(-0.065, Math.min(0.065, diff));
        }

        const speed = s.boost ? 4.4 : 2.7;
        const head = s.segs[0];
        const nx = head.x + Math.cos(s.angle) * speed;
        const ny = head.y + Math.sin(s.angle) * speed;

        s.segs.unshift({ x: nx, y: ny });

        // Mantém espaçamento suave
        const desiredSegs = Math.max(14, Math.floor(22 + s.score * 0.9));
        while (s.segs.length > desiredSegs) s.segs.pop();

        s.radius = Math.min(20, 9.5 + s.score * 0.045);

        // Comer orbes de comida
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

        // Colisão com a borda da arena
        const pHead = player.segs[0];
        if (Math.hypot(pHead.x, pHead.y) > WORLD_R) {
          endGame();
          return;
        }

        // Jogador bate no corpo de um bot -> fim de jogo
        for (const b of bots) {
          for (let i = 2; i < b.segs.length; i += 2) {
            const seg = b.segs[i];
            if (Math.hypot(pHead.x - seg.x, pHead.y - seg.y) < player.radius + b.radius - 3) {
              endGame();
              return;
            }
          }
        }

        // Bots batem no jogador ou em outros bots -> morrem e viram comida!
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
              player.score += 12; // Bônus imediato de tamanho ao abater!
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
        overlay.classList.add("show");
      }

      function drawSnake(s) {
        ctx.save();
        for (let i = s.segs.length - 1; i >= 0; i -= 2) {
          const seg = s.segs[i];
          ctx.fillStyle = i % 4 === 0 ? s.light : s.color;
          ctx.beginPath();
          ctx.arc(seg.x, seg.y, s.radius, 0, Math.PI * 2);
          ctx.fill();
        }
        const h = s.segs[0];
        ctx.translate(h.x, h.y);
        ctx.rotate(s.angle);
        for (const side of [-1, 1]) {
          ctx.fillStyle = "#ffffff";
          ctx.beginPath();
          ctx.arc(s.radius * 0.32, side * s.radius * 0.42, s.radius * 0.34, 0, Math.PI * 2);
          ctx.fill();
          ctx.fillStyle = "#0f172a";
          ctx.beginPath();
          ctx.arc(s.radius * 0.44, side * s.radius * 0.42, s.radius * 0.17, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.restore();
      }

      function drawWorld() {
        ctx.fillStyle = "#0b1120";
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        ctx.save();
        ctx.translate(canvas.width / 2 - camX, canvas.height / 2 - camY);

        // Grade hexagonal/quadriculada escura estilo Slither.io
        const step = 60;
        const startX = Math.floor((camX - canvas.width / 2) / step) * step;
        const startY = Math.floor((camY - canvas.height / 2) / step) * step;
        ctx.strokeStyle = "rgba(148, 163, 184, 0.08)";
        ctx.lineWidth = 1;
        for (let x = startX; x < camX + canvas.width / 2 + step; x += step) {
          ctx.beginPath(); ctx.moveTo(x, camY - canvas.height / 2); ctx.lineTo(x, camY + canvas.height / 2); ctx.stroke();
        }
        for (let y = startY; y < camY + canvas.height / 2 + step; y += step) {
          ctx.beginPath(); ctx.moveTo(camX - canvas.width / 2, y); ctx.lineTo(camX + canvas.width / 2, y); ctx.stroke();
        }

        // Borda luminosa da arena
        ctx.strokeStyle = "#ef4444";
        ctx.lineWidth = 8;
        ctx.beginPath();
        ctx.arc(0, 0, WORLD_R, 0, Math.PI * 2);
        ctx.stroke();

        // Orbes de comida
        for (const f of foods) {
          ctx.fillStyle = f.color;
          ctx.beginPath();
          ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
          ctx.fill();
        }

        // Cobras
        for (const b of bots) drawSnake(b);
        if (!gameOver) drawSnake(player);

        ctx.restore();
      }

      function updateHud() {
        const sc = Math.floor(player.score);
        lenEl.textContent = String(sc);
        killEl.textContent = String(kills);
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
        if (!gameOver) {
          updateSnake(player, false);
          for (const b of bots) updateSnake(b, true);
          checkCollisions();
          if (foods.length < 220) spawnRandomFoods(20);
          camX += (player.segs[0].x - camX) * 0.14;
          camY += (player.segs[0].y - camY) * 0.14;
          updateHud();
        }
        drawWorld();
        requestAnimationFrame(loop);
      }

      initGame();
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
