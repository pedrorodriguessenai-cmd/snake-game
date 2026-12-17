import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Google Snake - Streamlit Edition",
    page_icon="🐍",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.2rem;
            padding-bottom: 1rem;
            max-width: 720px;
        }
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

snake_game_html = r"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<style>
  * {
    box-sizing: border-box;
    user-select: none;
    -webkit-user-select: none;
    touch-action: none;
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
    max-width: 560px;
    border-radius: 14px;
    overflow: hidden;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.28);
    background: #578a34;
    transition: background 0.25s ease;
  }

  .top-bar {
    background: #4a752c;
    min-height: 62px;
    padding: 8px 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    color: #ffffff;
    transition: background 0.25s ease;
  }

  .scores {
    display: flex;
    align-items: center;
    gap: 20px;
  }

  .score-box {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 23px;
    font-weight: 700;
  }

  .top-controls {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }

  .speed-badge {
    background: rgba(255, 255, 255, 0.16);
    padding: 5px 11px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
  }

  .realistic-toggle {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(0, 0, 0, 0.22);
    border: 1px solid rgba(255, 255, 255, 0.28);
    color: #fff;
    padding: 5px 11px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.15s ease;
  }

  .realistic-toggle.active {
    background: #ffffff;
    color: #1b3610;
    border-color: #ffffff;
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
    transition: background 0.25s ease;
  }

  canvas {
    width: 100%;
    height: 100%;
    display: block;
    border-radius: 6px;
    cursor: crosshair;
  }

  /* Painel de customização (Cor, Fruta, Cenário) */
  .custom-panel {
    width: 100%;
    max-width: 560px;
    margin-top: 12px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 14px 16px;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    color: #1e293b;
  }

  @media (max-width: 540px) {
    .custom-panel {
      grid-template-columns: 1fr;
    }
  }

  .field {
    display: flex;
    flex-direction: column;
    gap: 5px;
  }

  .field label {
    font-size: 12px;
    font-weight: 700;
    color: #475569;
  }

  .field select {
    width: 100%;
    padding: 8px 10px;
    border-radius: 8px;
    border: 1px solid #cbd5e1;
    background: #ffffff;
    color: #0f172a;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    outline: none;
  }

  .field select:focus {
    border-color: #2563eb;
  }

  /* Tela de Fim de Jogo */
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
    transition: opacity 0.22s ease;
    padding: 20px;
  }

  .overlay.show {
    opacity: 1;
    pointer-events: all;
  }

  .modal {
    background: #4dc1f9;
    width: 100%;
    max-width: 310px;
    border-radius: 14px;
    padding: 24px 20px 20px;
    text-align: center;
    color: #fff;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.35);
    border: 3px solid rgba(255, 255, 255, 0.25);
  }

  .modal h2 {
    margin: 0 0 14px;
    font-size: 26px;
    font-weight: 800;
    text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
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
    color: #fff;
    border: none;
    border-radius: 10px;
    padding: 13px 20px;
    font-size: 17px;
    font-weight: 700;
    cursor: pointer;
    box-shadow: 0 4px 0 #0c3d94;
    transition: transform 0.08s ease, background 0.15s ease;
  }

  .btn-restart:hover {
    background: #1967e8;
  }

  .btn-restart:active {
    transform: translateY(2px);
    box-shadow: 0 2px 0 #0c3d94;
  }

  .hint {
    margin-top: 8px;
    font-size: 12.5px;
    color: #64748b;
    text-align: center;
  }
</style>
</head>
<body>

<div class="game-wrapper" id="gameWrapper">
  <div class="top-bar" id="topBar">
    <div class="scores">
      <div class="score-box" title="Placar atual">
        <span id="scoreFruitIcon">🍎</span>
        <span id="scoreDisplay">0</span>
      </div>
      <div class="score-box" title="Recorde salvo">
        <span>🏆</span>
        <span id="highScoreDisplay">0</span>
      </div>
    </div>

    <div class="top-controls">
      <button class="realistic-toggle" id="realisticBtn" title="Ativar ou desativar textura realista das frutas">
        ✨ Fruta Realista: OFF
      </button>
      <div class="speed-badge" id="speedDisplay">1.0x</div>
    </div>
  </div>

  <div class="board-container" id="boardContainer">
    <canvas id="gameCanvas" width="510" height="510"></canvas>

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

<!-- Controles de Cor, Fruta e Cenário -->
<div class="custom-panel">
  <div class="field">
    <label for="snakeColorSelect">🐍 Cor da Cobrinha</label>
    <select id="snakeColorSelect">
      <option value="blue">Azul Google</option>
      <option value="red">Vermelha Rubi</option>
      <option value="purple">Roxa Neon</option>
      <option value="orange">Laranja Vibrante</option>
      <option value="pink">Rosa Chiclete</option>
      <option value="cyan">Ciano Elétrico</option>
    </select>
  </div>

  <div class="field">
    <label for="fruitSelect">🍓 Fruta</label>
    <select id="fruitSelect">
      <option value="cycle">Trocar a cada ponto (Ciclo)</option>
      <option value="apple">🍎 Maçã</option>
      <option value="orange">🍊 Laranja</option>
      <option value="grape">🍇 Uva</option>
      <option value="strawberry">🍓 Morango</option>
      <option value="watermelon">🍉 Melancia</option>
      <option value="pineapple">🍍 Abacaxi</option>
    </select>
  </div>

  <div class="field">
    <label for="themeSelect">🌿 Cenário</label>
    <select id="themeSelect">
      <option value="classic">Clássico Verde</option>
      <option value="desert">Deserto Dourado</option>
      <option value="ocean">Oceano Azul</option>
      <option value="night">Noturno Escuro</option>
    </select>
  </div>
</div>

<div class="hint">
  🖱️ Mova o mouse no tabuleiro (ou deslize o dedo no celular) para guiar a cobrinha.
</div>

<script>
(() => {
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  const gameWrapper = document.getElementById("gameWrapper");
  const topBar = document.getElementById("topBar");
  const boardContainer = document.getElementById("boardContainer");

  const scoreEl = document.getElementById("scoreDisplay");
  const highScoreEl = document.getElementById("highScoreDisplay");
  const scoreFruitIconEl = document.getElementById("scoreFruitIcon");
  const speedEl = document.getElementById("speedDisplay");
  const realisticBtn = document.getElementById("realisticBtn");

  const snakeColorSelect = document.getElementById("snakeColorSelect");
  const fruitSelect = document.getElementById("fruitSelect");
  const themeSelect = document.getElementById("themeSelect");

  const overlay = document.getElementById("gameOverOverlay");
  const finalScoreEl = document.getElementById("finalScore");
  const finalHighScoreEl = document.getElementById("finalHighScore");
  const restartBtn = document.getElementById("restartBtn");

  // =========================================================================
  // MEMÓRIA E CONFIGURAÇÕES
  // =========================================================================
  const GRID_COUNT = 17;
  const CELL = canvas.width / GRID_COUNT;

  const SNAKE_PALETTES = {
    blue:   { head: "#4674e9", body: "#4e7cf6", eye: "#1b2845" },
    red:    { head: "#dc2626", body: "#ef4444", eye: "#450a0a" },
    purple: { head: "#7c3aed", body: "#8b5cf6", eye: "#2e1065" },
    orange: { head: "#ea580c", body: "#f97316", eye: "#431407" },
    pink:   { head: "#db2777", body: "#ec4899", eye: "#500724" },
    cyan:   { head: "#0891b2", body: "#06b6d4", eye: "#083344" },
  };

  const THEMES = {
    classic: {
      frame: "#578a34",
      bar: "#4a752c",
      light: "#aad751",
      dark: "#a2d149",
    },
    desert: {
      frame: "#c99b43",
      bar: "#b0822d",
      light: "#f6d78b",
      dark: "#ecc672",
    },
    ocean: {
      frame: "#1d6fa5",
      bar: "#155987",
      light: "#5ec2f2",
      dark: "#47b0e3",
    },
    night: {
      frame: "#1e293b",
      bar: "#0f172a",
      light: "#334155",
      dark: "#283548",
    },
  };

  const FRUIT_LIST = ["apple", "orange", "grape", "strawberry", "watermelon", "pineapple"];
  const FRUIT_EMOJI = {
    apple: "🍎",
    orange: "🍊",
    grape: "🍇",
    strawberry: "🍓",
    watermelon: "🍉",
    pineapple: "🍍",
  };

  // Armazenamento persistente (localStorage)
  const STORAGE_KEY = "google_snake_custom_highscore_v1";
  const PREFS_KEY = "google_snake_custom_prefs_v1";

  let highScore = Number(localStorage.getItem(STORAGE_KEY) || 0);
  highScoreEl.textContent = highScore;

  // Preferências em memória
  let prefs = {
    snakeColor: "blue",
    fruitMode: "cycle",
    theme: "classic",
    realisticFruit: false,
  };

  try {
    const savedPrefs = JSON.parse(localStorage.getItem(PREFS_KEY) || "null");
    if (savedPrefs) {
      prefs = { ...prefs, ...savedPrefs };
    }
  } catch (_) {}

  snakeColorSelect.value = prefs.snakeColor;
  fruitSelect.value = prefs.fruitMode;
  themeSelect.value = prefs.theme;

  // Estado do jogo em memória
  let snake = [];
  let dir = { x: 1, y: 0 };
  let nextDir = { x: 1, y: 0 };
  let fruit = { x: 12, y: 8, type: "apple" };
  let score = 0;
  let gameOver = false;
  let started = false;

  let baseStepMs = 240;
  let stepMs = baseStepMs;
  let minStepMs = 75;
  let lastTime = 0;
  let accumulator = 0;

  function applyThemeVisuals() {
    const t = THEMES[prefs.theme] || THEMES.classic;
    gameWrapper.style.background = t.frame;
    boardContainer.style.background = t.frame;
    topBar.style.background = t.bar;
  }

  function applyRealisticButtonVisuals() {
    if (prefs.realisticFruit) {
      realisticBtn.classList.add("active");
      realisticBtn.textContent = "✨ Fruta Realista: ON";
    } else {
      realisticBtn.classList.remove("active");
      realisticBtn.textContent = "✨ Fruta Realista: OFF";
    }
  }

  function savePrefs() {
    localStorage.setItem(PREFS_KEY, JSON.stringify(prefs));
  }

  function getCurrentFruitType() {
    if (prefs.fruitMode === "cycle") {
      return FRUIT_LIST[score % FRUIT_LIST.length];
    }
    return prefs.fruitMode;
  }

  function spawnFruit() {
    let valid = false;
    let fx = 0;
    let fy = 0;
    while (!valid) {
      fx = Math.floor(Math.random() * GRID_COUNT);
      fy = Math.floor(Math.random() * GRID_COUNT);
      valid = !snake.some((seg) => seg.x === fx && seg.y === fy);
    }
    const type = getCurrentFruitType();
    fruit = { x: fx, y: fy, type };
    scoreFruitIconEl.textContent = FRUIT_EMOJI[type] || "🍎";
  }

  function initGame() {
    snake = [
      { x: 5, y: 8 },
      { x: 4, y: 8 },
      { x: 3, y: 8 },
    ];
    dir = { x: 1, y: 0 };
    nextDir = { x: 1, y: 0 };
    score = 0;
    stepMs = baseStepMs;
    gameOver = false;
    started = false;
    accumulator = 0;

    scoreEl.textContent = "0";
    speedEl.textContent = "1.0x";
    spawnFruit();
    overlay.classList.remove("show");
    draw();
  }

  // =========================================================================
  // ENTRADAS (Mouse, Touch e Controles de Personalização)
  // =========================================================================
  function setDirection(nx, ny) {
    if (nx === -dir.x && ny === -dir.y) return;
    if (nx === 0 && ny === 0) return;
    nextDir = { x: nx, y: ny };
    started = true;
  }

  function updateDirectionFromPointer(clientX, clientY) {
    if (gameOver) return;
    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;

    const px = (clientX - rect.left) * scaleX;
    const py = (clientY - rect.top) * scaleY;

    const head = snake[0];
    const headX = (head.x + 0.5) * CELL;
    const headY = (head.y + 0.5) * CELL;

    const dx = px - headX;
    const dy = py - headY;

    if (Math.hypot(dx, dy) < CELL * 0.45) return;

    if (Math.abs(dx) > Math.abs(dy)) {
      setDirection(dx > 0 ? 1 : -1, 0);
    } else {
      setDirection(0, dy > 0 ? 1 : -1);
    }
  }

  canvas.addEventListener("mousemove", (e) => {
    updateDirectionFromPointer(e.clientX, e.clientY);
  });

  let touchStartX = null;
  let touchStartY = null;

  canvas.addEventListener("touchstart", (e) => {
    e.preventDefault();
    if (!e.touches.length) return;
    const t = e.touches[0];
    touchStartX = t.clientX;
    touchStartY = t.clientY;
    updateDirectionFromPointer(t.clientX, t.clientY);
  }, { passive: false });

  canvas.addEventListener("touchmove", (e) => {
    e.preventDefault();
    if (!e.touches.length) return;
    const t = e.touches[0];

    if (touchStartX !== null && touchStartY !== null) {
      const dx = t.clientX - touchStartX;
      const dy = t.clientY - touchStartY;
      if (Math.hypot(dx, dy) > 14) {
        if (Math.abs(dx) > Math.abs(dy)) {
          setDirection(dx > 0 ? 1 : -1, 0);
        } else {
          setDirection(0, dy > 0 ? 1 : -1);
        }
        touchStartX = t.clientX;
        touchStartY = t.clientY;
        return;
      }
    }
    updateDirectionFromPointer(t.clientX, t.clientY);
  }, { passive: false });

  snakeColorSelect.addEventListener("change", (e) => {
    prefs.snakeColor = e.target.value;
    savePrefs();
    draw();
  });

  fruitSelect.addEventListener("change", (e) => {
    prefs.fruitMode = e.target.value;
    savePrefs();
    const nextType = getCurrentFruitType();
    fruit.type = nextType;
    scoreFruitIconEl.textContent = FRUIT_EMOJI[nextType] || "🍎";
    draw();
  });

  themeSelect.addEventListener("change", (e) => {
    prefs.theme = e.target.value;
    savePrefs();
    applyThemeVisuals();
    draw();
  });

  realisticBtn.addEventListener("click", () => {
    prefs.realisticFruit = !prefs.realisticFruit;
    savePrefs();
    applyRealisticButtonVisuals();
    draw();
  });

  restartBtn.addEventListener("click", initGame);

  // =========================================================================
  // PROCESSOS (Movimento, Colisão, Pontuação, Velocidade e Frutas)
  // =========================================================================
  function step() {
    if (gameOver || !started) return;

    dir = { ...nextDir };
    const head = snake[0];
    let newX = head.x + dir.x;
    let newY = head.y + dir.y;

    // Sem obstáculos: atravessa bordas opostas
    if (newX < 0) newX = GRID_COUNT - 1;
    if (newX >= GRID_COUNT) newX = 0;
    if (newY < 0) newY = GRID_COUNT - 1;
    if (newY >= GRID_COUNT) newY = 0;

    const willEat = newX === fruit.x && newY === fruit.y;
    const bodyToCheck = willEat ? snake : snake.slice(0, snake.length - 1);
    const hitSelf = bodyToCheck.some((seg) => seg.x === newX && seg.y === newY);

    if (hitSelf) {
      endGame();
      return;
    }

    snake.unshift({ x: newX, y: newY });

    if (willEat) {
      score += 1;
      scoreEl.textContent = String(score);

      stepMs = Math.max(minStepMs, baseStepMs - score * 7);
      const factor = (baseStepMs / stepMs).toFixed(1);
      speedEl.textContent = `${factor}x`;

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

  function endGame() {
    gameOver = true;
    finalScoreEl.textContent = String(score);
    finalHighScoreEl.textContent = String(highScore);
    overlay.classList.add("show");
  }

  // =========================================================================
  // SAÍDA (Renderização no Canvas + Frutas com Textura Realista)
  // =========================================================================
  function drawBoard() {
    const t = THEMES[prefs.theme] || THEMES.classic;
    for (let y = 0; y < GRID_COUNT; y++) {
      for (let x = 0; x < GRID_COUNT; x++) {
        ctx.fillStyle = (x + y) % 2 === 0 ? t.light : t.dark;
        ctx.fillRect(x * CELL, y * CELL, CELL, CELL);
      }
    }
  }

  function drawRealisticFruit(type, cx, cy, r) {
    ctx.save();

    // Sombra de contato no chão
    ctx.fillStyle = "rgba(0, 0, 0, 0.22)";
    ctx.beginPath();
    ctx.ellipse(cx, cy + r * 0.88, r * 0.72, r * 0.24, 0, 0, Math.PI * 2);
    ctx.fill();

    if (type === "apple") {
      const grad = ctx.createRadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.1, cx, cy, r);
      grad.addColorStop(0, "#ff6b6b");
      grad.addColorStop(0.65, "#d91e2a");
      grad.addColorStop(1, "#7f0b12");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(cx - r * 0.22, cy + r * 0.08, r * 0.65, 0, Math.PI * 2);
      ctx.arc(cx + r * 0.22, cy + r * 0.08, r * 0.65, 0, Math.PI * 2);
      ctx.fill();

      // Brilho realista
      ctx.fillStyle = "rgba(255, 255, 255, 0.38)";
      ctx.beginPath();
      ctx.ellipse(cx - r * 0.36, cy - r * 0.22, r * 0.16, r * 0.28, -0.4, 0, Math.PI * 2);
      ctx.fill();

      // Caule e folha
      ctx.strokeStyle = "#5c3a21";
      ctx.lineWidth = Math.max(2, r * 0.14);
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(cx, cy - r * 0.45);
      ctx.quadraticCurveTo(cx + r * 0.08, cy - r * 0.85, cx + r * 0.18, cy - r * 0.92);
      ctx.stroke();

      ctx.fillStyle = "#3ca335";
      ctx.beginPath();
      ctx.ellipse(cx + r * 0.36, cy - r * 0.72, r * 0.32, r * 0.15, -0.4, 0, Math.PI * 2);
      ctx.fill();
    } else if (type === "orange") {
      const grad = ctx.createRadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.1, cx, cy, r * 0.85);
      grad.addColorStop(0, "#ffb347");
      grad.addColorStop(0.7, "#f97316");
      grad.addColorStop(1, "#b45309");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(cx, cy + r * 0.06, r * 0.76, 0, Math.PI * 2);
      ctx.fill();

      // Poros sutis da casca
      ctx.fillStyle = "rgba(124, 45, 18, 0.28)";
      const pores = [[-0.3, -0.1], [0.2, 0.25], [-0.1, 0.35], [0.35, -0.15], [0, -0.35]];
      for (const [px, py] of pores) {
        ctx.beginPath();
        ctx.arc(cx + px * r, cy + py * r, Math.max(1.2, r * 0.045), 0, Math.PI * 2);
        ctx.fill();
      }

      ctx.fillStyle = "#2e8b2c";
      ctx.beginPath();
      ctx.ellipse(cx + r * 0.22, cy - r * 0.76, r * 0.28, r * 0.13, -0.35, 0, Math.PI * 2);
      ctx.fill();
    } else if (type === "grape") {
      const berries = [
        [-0.36, -0.15], [0, -0.15], [0.36, -0.15],
        [-0.2, 0.2], [0.2, 0.2], [0, 0.55]
      ];
      for (const [bx, by] of berries) {
        const g = ctx.createRadialGradient(
          cx + bx * r - r * 0.1,
          cy + by * r - r * 0.1,
          r * 0.04,
          cx + bx * r,
          cy + by * r,
          r * 0.34
        );
        g.addColorStop(0, "#c084fc");
        g.addColorStop(0.7, "#7e22ce");
        g.addColorStop(1, "#3b0764");
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(cx + bx * r, cy + by * r, r * 0.31, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.strokeStyle = "#5c3a21";
      ctx.lineWidth = Math.max(2, r * 0.12);
      ctx.beginPath();
      ctx.moveTo(cx, cy - r * 0.45);
      ctx.lineTo(cx, cy - r * 0.85);
      ctx.stroke();
    } else if (type === "strawberry") {
      const grad = ctx.createLinearGradient(cx, cy - r * 0.7, cx, cy + r * 0.8);
      grad.addColorStop(0, "#ff4d6d");
      grad.addColorStop(1, "#b5172b");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.moveTo(cx - r * 0.7, cy - r * 0.35);
      ctx.quadraticCurveTo(cx, cy - r * 0.6, cx + r * 0.7, cy - r * 0.35);
      ctx.quadraticCurveTo(cx + r * 0.65, cy + r * 0.45, cx, cy + r * 0.82);
      ctx.quadraticCurveTo(cx - r * 0.65, cy + r * 0.45, cx - r * 0.7, cy - r * 0.35);
      ctx.fill();

      // Sementinhas amarelas
      ctx.fillStyle = "#fde047";
      const seeds = [
        [-0.35, -0.05], [0, -0.05], [0.35, -0.05],
        [-0.22, 0.28], [0.22, 0.28], [0, 0.52]
      ];
      for (const [sx, sy] of seeds) {
        ctx.beginPath();
        ctx.ellipse(cx + sx * r, cy + sy * r, r * 0.06, r * 0.09, 0, 0, Math.PI * 2);
        ctx.fill();
      }

      // Coroa verde
      ctx.fillStyle = "#22a034";
      ctx.beginPath();
      ctx.moveTo(cx - r * 0.55, cy - r * 0.42);
      ctx.lineTo(cx, cy - r * 0.15);
      ctx.lineTo(cx + r * 0.55, cy - r * 0.42);
      ctx.lineTo(cx, cy - r * 0.72);
      ctx.closePath();
      ctx.fill();
    } else if (type === "watermelon") {
      // Casca verde externa
      ctx.fillStyle = "#15803d";
      ctx.beginPath();
      ctx.arc(cx, cy + r * 0.15, r * 0.78, 0.15 * Math.PI, 0.85 * Math.PI);
      ctx.closePath();
      ctx.fill();

      // Parte branca interna
      ctx.fillStyle = "#ecfccb";
      ctx.beginPath();
      ctx.arc(cx, cy + r * 0.15, r * 0.66, 0.15 * Math.PI, 0.85 * Math.PI);
      ctx.closePath();
      ctx.fill();

      // Polpa vermelha suculenta
      const grad = ctx.createRadialGradient(cx, cy + r * 0.15, r * 0.05, cx, cy + r * 0.15, r * 0.62);
      grad.addColorStop(0, "#ff5c77");
      grad.addColorStop(1, "#dc2626");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(cx, cy + r * 0.15, r * 0.58, 0.15 * Math.PI, 0.85 * Math.PI);
      ctx.closePath();
      ctx.fill();

      // Sementes pretas
      ctx.fillStyle = "#1e1b18";
      const melonSeeds = [[-0.25, 0.35], [0, 0.42], [0.25, 0.35]];
      for (const [mx, my] of melonSeeds) {
        ctx.beginPath();
        ctx.ellipse(cx + mx * r, cy + my * r, r * 0.06, r * 0.1, 0, 0, Math.PI * 2);
        ctx.fill();
      }
    } else if (type === "pineapple") {
      // Coroa de folhas
      ctx.fillStyle = "#15803d";
      ctx.beginPath();
      ctx.moveTo(cx - r * 0.35, cy - r * 0.35);
      ctx.lineTo(cx, cy - r * 0.92);
      ctx.lineTo(cx + r * 0.35, cy - r * 0.35);
      ctx.closePath();
      ctx.fill();

      // Corpo dourado texturizado
      const grad = ctx.createLinearGradient(cx - r * 0.5, cy - r * 0.4, cx + r * 0.5, cy + r * 0.7);
      grad.addColorStop(0, "#facc15");
      grad.addColorStop(1, "#ca8a04");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.ellipse(cx, cy + r * 0.18, r * 0.56, r * 0.68, 0, 0, Math.PI * 2);
      ctx.fill();

      // Malha diagonal da textura do abacaxi
      ctx.strokeStyle = "rgba(133, 77, 14, 0.45)";
      ctx.lineWidth = Math.max(1.2, r * 0.06);
      for (let i = -1; i <= 1; i++) {
        ctx.beginPath();
        ctx.moveTo(cx - r * 0.42, cy + (i * 0.35 - 0.1) * r);
        ctx.lineTo(cx + r * 0.42, cy + (i * 0.35 + 0.35) * r);
        ctx.stroke();

        ctx.beginPath();
        ctx.moveTo(cx + r * 0.42, cy + (i * 0.35 - 0.1) * r);
        ctx.lineTo(cx - r * 0.42, cy + (i * 0.35 + 0.35) * r);
        ctx.stroke();
      }
    }

    ctx.restore();
  }

  function drawFruit() {
    const cx = (fruit.x + 0.5) * CELL;
    const cy = (fruit.y + 0.5) * CELL;
    const r = CELL * 0.44;

    if (prefs.realisticFruit) {
      drawRealisticFruit(fruit.type, cx, cy, r);
    } else {
      ctx.fillStyle = "rgba(0, 0, 0, 0.16)";
      ctx.beginPath();
      ctx.ellipse(cx, cy + CELL * 0.34, CELL * 0.30, CELL * 0.12, 0, 0, Math.PI * 2);
      ctx.fill();

      ctx.font = `${Math.floor(CELL * 0.78)}px "Apple Color Emoji", "Segoe UI Emoji", sans-serif`;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(FRUIT_EMOJI[fruit.type] || "🍎", cx, cy + 1);
    }
  }

  function drawSnake() {
    if (!snake.length) return;
    const palette = SNAKE_PALETTES[prefs.snakeColor] || SNAKE_PALETTES.blue;

    for (let i = snake.length - 1; i >= 0; i--) {
      const seg = snake[i];
      const cx = (seg.x + 0.5) * CELL;
      const cy = (seg.y + 0.5) * CELL;
      const radius = i === 0 ? CELL * 0.46 : CELL * 0.42;

      ctx.fillStyle = i === 0 ? palette.head : palette.body;
      ctx.beginPath();
      ctx.arc(cx, cy, radius, 0, Math.PI * 2);
      ctx.fill();

      if (i > 0) {
        const prev = snake[i - 1];
        const dx = prev.x - seg.x;
        const dy = prev.y - seg.y;
        if (Math.abs(dx) <= 1 && Math.abs(dy) <= 1) {
          ctx.strokeStyle = palette.body;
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

    ctx.fillStyle = palette.eye;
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

  applyThemeVisuals();
  applyRealisticButtonVisuals();
  initGame();
  requestAnimationFrame(loop);
})();
</script>
</body>
</html>
"""

components.html(snake_game_html, height=790, scrolling=False)
