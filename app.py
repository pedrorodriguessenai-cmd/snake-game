from textwrap import dedent
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Jogo da Cobrinha - Google Snake",
    page_icon="🐍",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    dedent(
        """
        <style>
            .block-container {
                padding-top: 1.2rem;
                padding-bottom: 1rem;
                max-width: 720px;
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
        justify-content: center;
      }
      .game-wrapper {
        width: 100%;
        max-width: 540px;
        border-radius: 14px;
        overflow: hidden;
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.26);
        background: #578a34;
      }
      .top-bar {
        background: #4a752c;
        height: 62px;
        padding: 0 20px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        color: #ffffff;
      }
      .scores {
        display: flex;
        align-items: center;
        gap: 22px;
      }
      .score-box {
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 24px;
        font-weight: 700;
      }
      .speed-badge {
        background: rgba(255, 255, 255, 0.16);
        padding: 5px 12px;
        border-radius: 999px;
        font-size: 13px;
        font-weight: 700;
      }
      .board-container {
        position: relative;
        width: 100%;
        aspect-ratio: 1 / 1;
        background: #578a34;
        padding: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
      }
      canvas {
        width: 100%;
        height: 100%;
        display: block;
        border-radius: 6px;
        cursor: pointer;
        outline: none;
        touch-action: none;
      }
      .overlay {
        position: absolute;
        inset: 0;
        background: rgba(0, 0, 0, 0.54);
        backdrop-filter: blur(2px);
        display: flex;
        align-items: center;
        justify-content: center;
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.2s ease;
        padding: 20px;
      }
      .overlay.show {
        opacity: 1;
        pointer-events: all;
      }
      .modal {
        background: #4dc1f9;
        width: 100%;
        max-width: 300px;
        border-radius: 14px;
        padding: 24px 20px 20px;
        text-align: center;
        color: #ffffff;
        box-shadow: 0 12px 28px rgba(0, 0, 0, 0.35);
        border: 3px solid rgba(255, 255, 255, 0.25);
      }
      .modal h2 {
        margin: 0 0 14px;
        font-size: 26px;
        font-weight: 800;
      }
      .modal-scores {
        display: flex;
        justify-content: space-around;
        background: rgba(0, 0, 0, 0.15);
        border-radius: 10px;
        padding: 12px 8px;
        margin-bottom: 18px;
      }
      .modal-stat {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 4px;
      }
      .modal-stat span.label {
        font-size: 12px;
        text-transform: uppercase;
        font-weight: 700;
        opacity: 0.92;
      }
      .modal-stat span.value {
        font-size: 26px;
        font-weight: 800;
      }
      .btn-restart {
        width: 100%;
        background: #1155cc;
        color: #ffffff;
        border: none;
        border-radius: 10px;
        padding: 13px 20px;
        font-size: 17px;
        font-weight: 700;
        cursor: pointer;
        box-shadow: 0 4px 0 #0c3d94;
      }
      .hint {
        margin-top: 10px;
        font-size: 13px;
        color: #64748b;
        text-align: center;
      }
    </style>
    """
)

BODY_BLOCK = dedent(
    """
    <body>
      <div class="game-wrapper">
        <div class="top-bar">
          <div class="scores">
            <div class="score-box" title="Placar atual">
              <span id="fruitIcon">🍎</span>
              <span id="scoreDisplay">0</span>
            </div>
            <div class="score-box" title="Recorde">
              <span>🏆</span>
              <span id="highScoreDisplay">0</span>
            </div>
          </div>
          <div class="speed-badge" id="speedDisplay">Velocidade: 1.0x</div>
        </div>

        <div class="board-container">
          <canvas id="gameCanvas" width="510" height="510" tabindex="0"></canvas>
          <div class="overlay" id="gameOverOverlay">
            <div class="modal">
              <h2>Fim de Jogo</h2>
              <div class="modal-scores">
                <div class="modal-stat">
                  <span class="label">Placar Final</span>
                  <span class="value" id="finalScore">0</span>
                </div>
                <div class="modal-stat">
                  <span class="label">Recorde</span>
                  <span class="value" id="finalHighScore">0</span>
                </div>
              </div>
              <button class="btn-restart" id="restartBtn">↻ Reiniciar</button>
            </div>
          </div>
        </div>
      </div>

      <div class="hint">
        ⌨️ Use <b>Setinhas (↑ ↓ ← →)</b> ou <b>W A S D</b> — ou mova o mouse / deslize no celular.
      </div>
    """
)

SCRIPT_BLOCK = dedent(
    """
    <script>
    (() => {
      const canvas = document.getElementById("gameCanvas");
      const ctx = canvas.getContext("2d");
      const scoreEl = document.getElementById("scoreDisplay");
      const highScoreEl = document.getElementById("highScoreDisplay");
      const fruitIconEl = document.getElementById("fruitIcon");
      const speedEl = document.getElementById("speedDisplay");
      const overlay = document.getElementById("gameOverOverlay");
      const finalScoreEl = document.getElementById("finalScore");
      const finalHighScoreEl = document.getElementById("finalHighScore");
      const restartBtn = document.getElementById("restartBtn");

      // Memória e configurações do tabuleiro
      const GRID_COUNT = 17;
      const CELL = canvas.width / GRID_COUNT;
      const COLORS = {
        lightTile: "#aad751",
        darkTile: "#a2d149",
        snakeHead: "#4674e9",
        snakeBody: "#4e7cf6",
        pupil: "#1b2845",
      };
      const FRUITS = ["🍎", "🍊", "🍇", "🍓", "🍉", "🍒", "🍍", "🥝", "🍌", "🍑"];

      // Armazenamento persistente do recorde
      const STORAGE_KEY = "google_snake_recorde_v1";
      let highScore = Number(localStorage.getItem(STORAGE_KEY) || 0);
      highScoreEl.textContent = String(highScore);

      // Estado em memória
      let snake = [];
      let dir = { x: 1, y: 0 };
      let dirQueue = [];
      let fruit = { x: 12, y: 8, emoji: "🍎" };
      let score = 0;
      let gameOver = false;
      let started = false;

      // Velocidade inicial baixa, aumentando a cada fruta
      const baseStepMs = 240;
      const minStepMs = 75;
      let stepMs = baseStepMs;
      let lastTime = 0;
      let accumulator = 0;

      function focusCanvas() {
        try {
          canvas.focus({ preventScroll: true });
        } catch (_) {
          canvas.focus();
        }
      }

      function spawnFruit() {
        let fx = 0;
        let fy = 0;
        let valid = false;
        while (!valid) {
          fx = Math.floor(Math.random() * GRID_COUNT);
          fy = Math.floor(Math.random() * GRID_COUNT);
          valid = !snake.some((seg) => seg.x === fx && seg.y === fy);
        }
        const emoji = FRUITS[score % FRUITS.length];
        fruit = { x: fx, y: fy, emoji };
        fruitIconEl.textContent = emoji;
      }

      function initGame() {
        snake = [
          { x: 5, y: 8 },
          { x: 4, y: 8 },
          { x: 3, y: 8 },
        ];
        dir = { x: 1, y: 0 };
        dirQueue = [];
        score = 0;
        stepMs = baseStepMs;
        gameOver = false;
        started = false;
        accumulator = 0;

        scoreEl.textContent = "0";
        speedEl.textContent = "Velocidade: 1.0x";
        spawnFruit();
        overlay.classList.remove("show");
        draw();
        focusCanvas();
      }

      // Entradas: teclado (setas e WASD), mouse e touch
      function enqueueDirection(nx, ny) {
        if (gameOver || (nx === 0 && ny === 0)) return;
        const last = dirQueue.length ? dirQueue[dirQueue.length - 1] : dir;
        if (nx === -last.x && ny === -last.y) return;
        if (nx === last.x && ny === last.y) return;
        if (dirQueue.length < 2) {
          dirQueue.push({ x: nx, y: ny });
        }
        started = true;
      }

      function handleKey(e) {
        const key = (e.key || "").toLowerCase();
        const code = e.code || "";

        const up = key === "arrowup" || code === "ArrowUp" || key === "w" || code === "KeyW";
        const down = key === "arrowdown" || code === "ArrowDown" || key === "s" || code === "KeyS";
        const left = key === "arrowleft" || code === "ArrowLeft" || key === "a" || code === "KeyA";
        const right = key === "arrowright" || code === "ArrowRight" || key === "d" || code === "KeyD";

        if (up || down || left || right || key === " ") {
          e.preventDefault();
          e.stopPropagation();
        }

        if (up) enqueueDirection(0, -1);
        else if (down) enqueueDirection(0, 1);
        else if (left) enqueueDirection(-1, 0);
        else if (right) enqueueDirection(1, 0);
        else if ((key === "enter" || key === " ") && gameOver) {
          initGame();
        }
      }

      window.addEventListener("keydown", handleKey, { capture: true, passive: false });
      document.addEventListener("keydown", handleKey, { capture: true, passive: false });
      canvas.addEventListener("pointerdown", focusCanvas);

      function updateFromPointer(clientX, clientY) {
        if (gameOver) return;
        const rect = canvas.getBoundingClientRect();
        const px = ((clientX - rect.left) * canvas.width) / rect.width;
        const py = ((clientY - rect.top) * canvas.height) / rect.height;
        const head = snake[0];
        const dx = px - (head.x + 0.5) * CELL;
        const dy = py - (head.y + 0.5) * CELL;

        if (Math.hypot(dx, dy) < CELL * 0.45) return;
        if (Math.abs(dx) > Math.abs(dy)) {
          enqueueDirection(dx > 0 ? 1 : -1, 0);
        } else {
          enqueueDirection(0, dy > 0 ? 1 : -1);
        }
      }

      canvas.addEventListener("mousemove", (e) => {
        updateFromPointer(e.clientX, e.clientY);
      });

      let touchStartX = null;
      let touchStartY = null;

      canvas.addEventListener("touchstart", (e) => {
        e.preventDefault();
        focusCanvas();
        if (!e.touches.length) return;
        const t = e.touches[0];
        touchStartX = t.clientX;
        touchStartY = t.clientY;
        updateFromPointer(t.clientX, t.clientY);
      }, { passive: false });

      canvas.addEventListener("touchmove", (e) => {
        e.preventDefault();
        if (!e.touches.length) return;
        const t = e.touches[0];
        if (touchStartX !== null && touchStartY !== null) {
          const dx = t.clientX - touchStartX;
          const dy = t.clientY - touchStartY;
          if (Math.hypot(dx, dy) > 14) {
            if (Math.abs(dx) > Math.abs(dy)) enqueueDirection(dx > 0 ? 1 : -1, 0);
            else enqueueDirection(0, dy > 0 ? 1 : -1);
            touchStartX = t.clientX;
            touchStartY = t.clientY;
            return;
          }
        }
        updateFromPointer(t.clientX, t.clientY);
      }, { passive: false });

      restartBtn.addEventListener("click", initGame);

      // Processos: movimento, frutas, velocidade e colisão com o próprio corpo
      function step() {
        if (gameOver || !started) return;
        if (dirQueue.length > 0) {
          dir = dirQueue.shift();
        }

        const head = snake[0];
        let nx = head.x + dir.x;
        let ny = head.y + dir.y;

        // Tela aberta sem obstáculos: atravessa pelas bordas opostas
        if (nx < 0) nx = GRID_COUNT - 1;
        if (nx >= GRID_COUNT) nx = 0;
        if (ny < 0) ny = GRID_COUNT - 1;
        if (ny >= GRID_COUNT) ny = 0;

        const willEat = nx === fruit.x && ny === fruit.y;
        const body = willEat ? snake : snake.slice(0, snake.length - 1);
        const hitSelf = body.some((seg) => seg.x === nx && seg.y === ny);

        if (hitSelf) {
          gameOver = true;
          finalScoreEl.textContent = String(score);
          finalHighScoreEl.textContent = String(highScore);
          overlay.classList.add("show");
          return;
        }

        snake.unshift({ x: nx, y: ny });

        if (willEat) {
          score += 1;
          scoreEl.textContent = String(score);

          stepMs = Math.max(minStepMs, baseStepMs - score * 7);
          const factor = (baseStepMs / stepMs).toFixed(1);
          speedEl.textContent = "Velocidade: " + factor + "x";

          if (score > highScore) {
            highScore = score;
            highScoreEl.textContent = String(highScore);
            localStorage.setItem(STORAGE_KEY, String(highScore));
          }

          spawnFruit();
        } else {
          snake.pop();
        }
      }

      // Saída: renderização no estilo Google Snake
      function drawBoard() {
        for (let y = 0; y < GRID_COUNT; y++) {
          for (let x = 0; x < GRID_COUNT; x++) {
            ctx.fillStyle = (x + y) % 2 === 0 ? COLORS.lightTile : COLORS.darkTile;
            ctx.fillRect(x * CELL, y * CELL, CELL, CELL);
          }
        }
      }

      function drawFruit() {
        const cx = (fruit.x + 0.5) * CELL;
        const cy = (fruit.y + 0.5) * CELL;

        ctx.fillStyle = "rgba(0, 0, 0, 0.16)";
        ctx.beginPath();
        ctx.ellipse(cx, cy + CELL * 0.34, CELL * 0.3, CELL * 0.12, 0, 0, Math.PI * 2);
        ctx.fill();

        ctx.font = Math.floor(CELL * 0.78) + 'px "Apple Color Emoji", "Segoe UI Emoji", sans-serif';
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillText(fruit.emoji, cx, cy + 1);
      }

      function drawSnake() {
        if (!snake.length) return;

        for (let i = snake.length - 1; i >= 0; i--) {
          const seg = snake[i];
          const cx = (seg.x + 0.5) * CELL;
          const cy = (seg.y + 0.5) * CELL;
          const radius = i === 0 ? CELL * 0.46 : CELL * 0.42;

          ctx.fillStyle = i === 0 ? COLORS.snakeHead : COLORS.snakeBody;
          ctx.beginPath();
          ctx.arc(cx, cy, radius, 0, Math.PI * 2);
          ctx.fill();

          if (i > 0) {
            const prev = snake[i - 1];
            const dx = prev.x - seg.x;
            const dy = prev.y - seg.y;
            if (Math.abs(dx) <= 1 && Math.abs(dy) <= 1) {
              ctx.strokeStyle = COLORS.snakeBody;
              ctx.lineWidth = radius * 1.92;
              ctx.lineCap = "round";
              ctx.beginPath();
              ctx.moveTo(cx, cy);
              ctx.lineTo((prev.x + 0.5) * CELL, (prev.y + 0.5) * CELL);
              ctx.stroke();
            }
          }
        }

        const head = snake[0];
        const hx = (head.x + 0.5) * CELL;
        const hy = (head.y + 0.5) * CELL;
        const perpX = -dir.y;
        const perpY = dir.x;

        const e1x = hx + dir.x * CELL * 0.14 + perpX * CELL * 0.19;
        const e1y = hy + dir.y * CELL * 0.14 + perpY * CELL * 0.19;
        const e2x = hx + dir.x * CELL * 0.14 - perpX * CELL * 0.19;
        const e2y = hy + dir.y * CELL * 0.14 - perpY * CELL * 0.19;

        ctx.fillStyle = "#ffffff";
        ctx.beginPath();
        ctx.arc(e1x, e1y, CELL * 0.13, 0, Math.PI * 2);
        ctx.arc(e2x, e2y, CELL * 0.13, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = COLORS.pupil;
        ctx.beginPath();
        ctx.arc(e1x + dir.x * 2, e1y + dir.y * 2, CELL * 0.065, 0, Math.PI * 2);
        ctx.arc(e2x + dir.x * 2, e2y + dir.y * 2, CELL * 0.065, 0, Math.PI * 2);
        ctx.fill();
      }

      function draw() {
        drawBoard();
        drawFruit();
        drawSnake();
      }

      function loop(timestamp) {
        if (!lastTime) lastTime = timestamp;
        const delta = timestamp - lastTime;
        lastTime = timestamp;

        if (!gameOver && started) {
          accumulator += delta;
          while (accumulator >= stepMs) {
            step();
            accumulator -= stepMs;
          }
        }

        draw();
        requestAnimationFrame(loop);
      }

      initGame();
      requestAnimationFrame(loop);
    })();
    </script>
    </body>
    """
)

FULL_HTML = "<!DOCTYPE html><html lang='pt-BR'><head><meta charset='UTF-8'/><meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no'/>" + STYLE_BLOCK + BODY_BLOCK + SCRIPT_BLOCK + "</html>"

components.html(FULL_HTML, height=660, scrolling=False)
