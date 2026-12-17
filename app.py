import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Google Snake - Serpente Edition",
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
    outline: none;
  }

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

  .overlay {
    position: absolute;
    inset: 0;
    background: rgba(0, 0, 0, 0.56);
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
    line-height: 1.4;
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
      <button class="realistic-toggle active" id="realisticBtn" title="Ativar ou desativar textura realista das frutas">
        ✨ Fruta Realista: ON
      </button>
      <div class="speed-badge" id="speedDisplay">1.0x</div>
    </div>
  </div>

  <div class="board-container" id="boardContainer">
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

<div class="custom-panel">
  <div class="field">
    <label for="snakeColorSelect">🐍 Cor da Serpente</label>
    <select id="snakeColorSelect">
      <option value="emerald">Esmeralda Selvagem</option>
      <option value="blue">Azul Real</option>
      <option value="crimson">Coral Vermelha</option>
      <option value="purple">Píton Roxa</option>
      <option value="amber">Cobra Dourada</option>
      <option value="obsidian">Mamba Escura</option>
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
  ⌨️ Use <b>W A S D</b> ou as <b>Setinhas (↑ ↓ ← →)</b> — ou mova o mouse / deslize no celular.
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

  const GRID_COUNT = 17;
  const CELL = canvas.width / GRID_COUNT;

  const SNAKE_PALETTES = {
    emerald:  { dark: "#14532d", mid: "#16a34a", light: "#4ade80", stripe: "#052e16", eye: "#facc15" },
    blue:     { dark: "#1e3a8a", mid: "#2563eb", light: "#60a5fa", stripe: "#172554", eye: "#fde047" },
    crimson:  { dark: "#7f1d1d", mid: "#dc2626", light: "#f87171", stripe: "#450a0a", eye: "#fef08a" },
    purple:   { dark: "#4c1d95", mid: "#7c3aed", light: "#c4b5fd", stripe: "#2e1065", eye: "#fde047" },
    amber:    { dark: "#78350f", mid: "#d97706", light: "#fcd34d", stripe: "#451a03", eye: "#fef9c3" },
    obsidian: { dark: "#0f172a", mid: "#334155", light: "#94a3b8", stripe: "#020617", eye: "#ef4444" },
  };

  const THEMES = {
    classic: { frame: "#578a34", bar: "#4a752c", light: "#aad751", dark: "#a2d149" },
    desert:  { frame: "#c99b43", bar: "#b0822d", light: "#f6d78b", dark: "#ecc672" },
    ocean:   { frame: "#1d6fa5", bar: "#155987", light: "#5ec2f2", dark: "#47b0e3" },
    night:   { frame: "#1e293b", bar: "#0f172a", light: "#334155", dark: "#283548" },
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

  const STORAGE_KEY = "google_snake_serpente_highscore_v2";
  const PREFS_KEY = "google_snake_serpente_prefs_v2";

  let highScore = Number(localStorage.getItem(STORAGE_KEY) || 0);
  highScoreEl.textContent = highScore;

  let prefs = {
    snakeColor: "emerald",
    fruitMode: "cycle",
    theme: "classic",
    realisticFruit: true,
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
  let animTime = 0;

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
      { x: 2, y: 8 },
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

  function setDirection(nx, ny) {
    if (gameOver) return;
    if (nx === -dir.x && ny === -dir.y) return;
    if (nx === 0 && ny === 0) return;
    nextDir = { x: nx, y: ny };
    started = true;
  }

  window.addEventListener("keydown", (e) => {
    const key = e.key.toLowerCase();
    if (["arrowup", "arrowdown", "arrowleft", "arrowright", " "].includes(key)) {
      e.preventDefault();
    }

    if (key === "w" || key === "arrowup") {
      setDirection(0, -1);
    } else if (key === "s" || key === "arrowdown") {
      setDirection(0, 1);
    } else if (key === "a" || key === "arrowleft") {
      setDirection(-1, 0);
    } else if (key === "d" || key === "arrowright") {
      setDirection(1, 0);
    } else if ((key === "enter" || key === " ") && gameOver) {
      initGame();
    }
  });

  canvas.addEventListener("mousedown", () => canvas.focus());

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

  function step() {
    if (gameOver || !started) return;

    dir = { ...nextDir };
    const head = snake[0];
    let newX = head.x + dir.x;
    let newY = head.y + dir.y;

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

    ctx.fillStyle = "rgba(0, 0, 0, 0.28)";
    ctx.beginPath();
    ctx.ellipse(cx + 1, cy + r * 0.86, r * 0.78, r * 0.26, 0, 0, Math.PI * 2);
    ctx.fill();

    if (type === "apple") {
      const grad = ctx.createRadialGradient(cx - r * 0.28, cy - r * 0.28, r * 0.08, cx, cy + r * 0.05, r * 1.05);
      grad.addColorStop(0, "#ff7b7b");
      grad.addColorStop(0.45, "#e11d2e");
      grad.addColorStop(0.85, "#991b1b");
      grad.addColorStop(1, "#5c0a0a");
      ctx.fillStyle = grad;

      ctx.beginPath();
      ctx.arc(cx - r * 0.24, cy + r * 0.08, r * 0.68, 0, Math.PI * 2);
      ctx.arc(cx + r * 0.24, cy + r * 0.08, r * 0.68, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "rgba(255, 255, 255, 0.42)";
      ctx.beginPath();
      ctx.ellipse(cx - r * 0.4, cy - r * 0.22, r * 0.16, r * 0.34, -0.42, 0, Math.PI * 2);
      ctx.fill();

      ctx.strokeStyle = "#4a2c16";
      ctx.lineWidth = Math.max(2.6, r * 0.15);
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(cx, cy - r * 0.42);
      ctx.quadraticCurveTo(cx + r * 0.06, cy - r * 0.88, cx + r * 0.2, cy - r * 0.98);
      ctx.stroke();

      const leafGrad = ctx.createLinearGradient(cx, cy - r * 0.8, cx + r * 0.65, cy - r * 0.55);
      leafGrad.addColorStop(0, "#4ade80");
      leafGrad.addColorStop(1, "#15803d");
      ctx.fillStyle = leafGrad;
      ctx.beginPath();
      ctx.ellipse(cx + r * 0.4, cy - r * 0.72, r * 0.38, r * 0.18, -0.35, 0, Math.PI * 2);
      ctx.fill();
    } else if (type === "orange") {
      const grad = ctx.createRadialGradient(cx - r * 0.28, cy - r * 0.28, r * 0.08, cx, cy, r * 0.96);
      grad.addColorStop(0, "#fed7aa");
      grad.addColorStop(0.28, "#fb923c");
      grad.addColorStop(0.78, "#ea580c");
      grad.addColorStop(1, "#9a3412");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(cx, cy + r * 0.04, r * 0.84, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "rgba(124, 45, 18, 0.32)";
      const pores = [
        [-0.38, -0.18], [-0.12, 0.32], [0.28, 0.24], [0.42, -0.12],
        [0.05, -0.4], [-0.32, 0.22], [0.18, -0.25], [0.02, 0.05]
      ];
      for (const [px, py] of pores) {
        ctx.beginPath();
        ctx.arc(cx + px * r, cy + py * r, Math.max(1.3, r * 0.05), 0, Math.PI * 2);
        ctx.fill();
      }

      ctx.fillStyle = "#16a34a";
      ctx.beginPath();
      ctx.ellipse(cx + r * 0.26, cy - r * 0.8, r * 0.34, r * 0.15, -0.35, 0, Math.PI * 2);
      ctx.fill();
    } else if (type === "grape") {
      const berries = [
        [-0.4, -0.18], [0, -0.2], [0.4, -0.18],
        [-0.24, 0.2], [0.24, 0.2], [0, 0.56]
      ];
      for (const [bx, by] of berries) {
        const g = ctx.createRadialGradient(
          cx + bx * r - r * 0.12,
          cy + by * r - r * 0.12,
          r * 0.04,
          cx + bx * r,
          cy + by * r,
          r * 0.39
        );
        g.addColorStop(0, "#e9d5ff");
        g.addColorStop(0.35, "#a855f7");
        g.addColorStop(0.8, "#6b21a8");
        g.addColorStop(1, "#3b0764");
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(cx + bx * r, cy + by * r, r * 0.36, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.strokeStyle = "#4a2c16";
      ctx.lineWidth = Math.max(2.4, r * 0.13);
      ctx.beginPath();
      ctx.moveTo(cx, cy - r * 0.45);
      ctx.lineTo(cx, cy - r * 0.92);
      ctx.stroke();
    } else if (type === "strawberry") {
      const grad = ctx.createRadialGradient(cx - r * 0.25, cy - r * 0.2, r * 0.08, cx, cy + r * 0.15, r * 0.98);
      grad.addColorStop(0, "#ff758f");
      grad.addColorStop(0.5, "#e11d48");
      grad.addColorStop(1, "#881337");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.moveTo(cx - r * 0.78, cy - r * 0.38);
      ctx.quadraticCurveTo(cx, cy - r * 0.65, cx + r * 0.78, cy - r * 0.38);
      ctx.quadraticCurveTo(cx + r * 0.72, cy + r * 0.48, cx, cy + r * 0.9);
      ctx.quadraticCurveTo(cx - r * 0.72, cy + r * 0.48, cx - r * 0.78, cy - r * 0.38);
      ctx.fill();

      ctx.fillStyle = "#fde047";
      const seeds = [
        [-0.4, -0.06], [0, -0.08], [0.4, -0.06],
        [-0.25, 0.26], [0.25, 0.26], [0, 0.56],
        [-0.18, -0.26], [0.18, -0.26]
      ];
      for (const [sx, sy] of seeds) {
        ctx.beginPath();
        ctx.ellipse(cx + sx * r, cy + sy * r, r * 0.065, r * 0.1, 0, 0, Math.PI * 2);
        ctx.fill();
      }

      ctx.fillStyle = "#16a34a";
      ctx.beginPath();
      ctx.moveTo(cx - r * 0.62, cy - r * 0.44);
      ctx.lineTo(cx, cy - r * 0.16);
      ctx.lineTo(cx + r * 0.62, cy - r * 0.44);
      ctx.lineTo(cx + r * 0.22, cy - r * 0.72);
      ctx.lineTo(cx, cy - r * 0.9);
      ctx.lineTo(cx - r * 0.22, cy - r * 0.72);
      ctx.closePath();
      ctx.fill();
    } else if (type === "watermelon") {
      ctx.fillStyle = "#14532d";
      ctx.beginPath();
      ctx.arc(cx, cy + r * 0.1, r * 0.92, 0.12 * Math.PI, 0.88 * Math.PI);
      ctx.closePath();
      ctx.fill();

      ctx.fillStyle = "#ecfccb";
      ctx.beginPath();
      ctx.arc(cx, cy + r * 0.1, r * 0.78, 0.12 * Math.PI, 0.88 * Math.PI);
      ctx.closePath();
      ctx.fill();

      const grad = ctx.createRadialGradient(cx, cy + r * 0.1, r * 0.06, cx, cy + r * 0.1, r * 0.72);
      grad.addColorStop(0, "#ff6b81");
      grad.addColorStop(0.65, "#e11d48");
      grad.addColorStop(1, "#9f1239");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(cx, cy + r * 0.1, r * 0.69, 0.12 * Math.PI, 0.88 * Math.PI);
      ctx.closePath();
      ctx.fill();

      ctx.fillStyle = "#1c1917";
      const melonSeeds = [[-0.3, 0.34], [0, 0.45], [0.3, 0.34], [-0.14, 0.24], [0.14, 0.24]];
      for (const [mx, my] of melonSeeds) {
        ctx.beginPath();
        ctx.ellipse(cx + mx * r, cy + my * r, r * 0.06, r * 0.11, 0, 0, Math.PI * 2);
        ctx.fill();
      }
    } else if (type === "pineapple") {
      ctx.fillStyle = "#15803d";
      ctx.beginPath();
      ctx.moveTo(cx - r * 0.44, cy - r * 0.38);
      ctx.lineTo(cx - r * 0.16, cy - r * 0.86);
      ctx.lineTo(cx, cy - r * 0.98);
      ctx.lineTo(cx + r * 0.16, cy - r * 0.86);
      ctx.lineTo(cx + r * 0.44, cy - r * 0.38);
      ctx.closePath();
      ctx.fill();

      const grad = ctx.createLinearGradient(cx - r * 0.55, cy - r * 0.4, cx + r * 0.55, cy + r * 0.78);
      grad.addColorStop(0, "#fde047");
      grad.addColorStop(0.6, "#eab308");
      grad.addColorStop(1, "#a16207");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.ellipse(cx, cy + r * 0.2, r * 0.64, r * 0.74, 0, 0, Math.PI * 2);
      ctx.fill();

      ctx.strokeStyle = "rgba(113, 63, 18, 0.5)";
      ctx.lineWidth = Math.max(1.5, r * 0.07);
      for (let i = -1; i <= 1; i++) {
        ctx.beginPath();
        ctx.moveTo(cx - r * 0.48, cy + (i * 0.36 - 0.08) * r);
        ctx.lineTo(cx + r * 0.48, cy + (i * 0.36 + 0.38) * r);
        ctx.stroke();

        ctx.beginPath();
        ctx.moveTo(cx + r * 0.48, cy + (i * 0.36 - 0.08) * r);
        ctx.lineTo(cx - r * 0.48, cy + (i * 0.36 + 0.38) * r);
        ctx.stroke();
      }
    }

    ctx.restore();
  }

  function drawFruit() {
    const cx = (fruit.x + 0.5) * CELL;
    const cy = (fruit.y + 0.5) * CELL;
    const r = CELL * 0.56;

    if (prefs.realisticFruit) {
      drawRealisticFruit(fruit.type, cx, cy, r);
    } else {
      ctx.fillStyle = "rgba(0, 0, 0, 0.18)";
      ctx.beginPath();
      ctx.ellipse(cx, cy + CELL * 0.38, CELL * 0.35, CELL * 0.13, 0, 0, Math.PI * 2);
      ctx.fill();

      ctx.font = `${Math.floor(CELL * 0.94)}px "Apple Color Emoji", "Segoe UI Emoji", sans-serif`;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(FRUIT_EMOJI[fruit.type] || "🍎", cx, cy + 1);
    }
  }

  function drawSerpent() {
    if (!snake.length) return;
    const p = SNAKE_PALETTES[prefs.snakeColor] || SNAKE_PALETTES.emerald;

    ctx.save();
    ctx.fillStyle = "rgba(0, 0, 0, 0.20)";
    for (let i = snake.length - 1; i >= 0; i--) {
      const seg = snake[i];
      const cx = (seg.x + 0.5) * CELL;
      const cy = (seg.y + 0.5) * CELL;
      const t = i / Math.max(1, snake.length - 1);
      const radius = CELL * (0.48 - t * 0.18);
      ctx.beginPath();
      ctx.arc(cx + 2, cy + 4, radius, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();

    for (let i = snake.length - 1; i >= 1; i--) {
      const seg = snake[i];
      const prev = snake[i - 1];
      const cx = (seg.x + 0.5) * CELL;
      const cy = (seg.y + 0.5) * CELL;
      const t = i / Math.max(1, snake.length - 1);
      const radius = CELL * (0.46 - t * 0.20);

      const dx = prev.x - seg.x;
      const dy = prev.y - seg.y;
      if (Math.abs(dx) <= 1 && Math.abs(dy) <= 1) {
        ctx.strokeStyle = p.dark;
        ctx.lineWidth = radius * 2.05;
        ctx.lineCap = "round";
        ctx.beginPath();
        ctx.moveTo(cx, cy);
        ctx.lineTo((prev.x + 0.5) * CELL, (prev.y + 0.5) * CELL);
        ctx.stroke();

        ctx.strokeStyle = p.mid;
        ctx.lineWidth = radius * 1.68;
        ctx.beginPath();
        ctx.moveTo(cx, cy);
        ctx.lineTo((prev.x + 0.5) * CELL, (prev.y + 0.5) * CELL);
        ctx.stroke();
      }

      const g = ctx.createRadialGradient(cx - radius * 0.28, cy - radius * 0.28, radius * 0.08, cx, cy, radius * 1.05);
      g.addColorStop(0, p.light);
      g.addColorStop(0.55, p.mid);
      g.addColorStop(1, p.dark);
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(cx, cy, radius, 0, Math.PI * 2);
      ctx.fill();

      if (i % 2 === 1 && radius > 4.5) {
        ctx.fillStyle = p.stripe;
        ctx.globalAlpha = 0.55;
        ctx.beginPath();
        ctx.arc(cx, cy, radius * 0.44, 0, Math.PI * 2);
        ctx.fill();
        ctx.globalAlpha = 1;
      }
    }

    const head = snake[0];
    const hx = (head.x + 0.5) * CELL;
    const hy = (head.y + 0.5) * CELL;
    const angle = Math.atan2(dir.y, dir.x);

    ctx.save();
    ctx.translate(hx, hy);
    ctx.rotate(angle);

    const tonguePhase = Math.sin(animTime * 0.008);
    if (tonguePhase > 0.35 && !gameOver) {
      const ext = (tonguePhase - 0.35) / 0.65;
      const len = CELL * (0.36 + ext * 0.36);
      ctx.strokeStyle = "#ef4444";
      ctx.lineWidth = 2.2;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(CELL * 0.45, 0);
      ctx.lineTo(CELL * 0.45 + len, 0);
      ctx.moveTo(CELL * 0.45 + len, 0);
      ctx.lineTo(CELL * 0.45 + len + 6, -4.5);
      ctx.moveTo(CELL * 0.45 + len, 0);
      ctx.lineTo(CELL * 0.45 + len + 6, 4.5);
      ctx.stroke();
    }

    const hg = ctx.createRadialGradient(-CELL * 0.08, -CELL * 0.14, 2, 0, 0, CELL * 0.68);
    hg.addColorStop(0, p.light);
    hg.addColorStop(0.55, p.mid);
    hg.addColorStop(1, p.dark);
    ctx.fillStyle = hg;
    ctx.beginPath();
    ctx.moveTo(CELL * 0.62, 0);
    ctx.quadraticCurveTo(CELL * 0.42, -CELL * 0.42, -CELL * 0.25, -CELL * 0.46);
    ctx.quadraticCurveTo(-CELL * 0.56, 0, -CELL * 0.25, CELL * 0.46);
    ctx.quadraticCurveTo(CELL * 0.42, CELL * 0.42, CELL * 0.62, 0);
    ctx.closePath();
    ctx.fill();

    ctx.fillStyle = p.stripe;
    ctx.globalAlpha = 0.5;
    ctx.beginPath();
    ctx.ellipse(-CELL * 0.05, 0, CELL * 0.2, CELL * 0.12, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.globalAlpha = 1;

    ctx.fillStyle = p.stripe;
    ctx.beginPath();
    ctx.arc(CELL * 0.42, -CELL * 0.11, 1.8, 0, Math.PI * 2);
    ctx.arc(CELL * 0.42, CELL * 0.11, 1.8, 0, Math.PI * 2);
    ctx.fill();

    for (const side of [-1, 1]) {
      const ex = CELL * 0.12;
      const ey = side * CELL * 0.24;

      ctx.fillStyle = p.eye;
      ctx.beginPath();
      ctx.ellipse(ex, ey, CELL * 0.13, CELL * 0.1, 0, 0, Math.PI * 2);
      ctx.fill();

      ctx.strokeStyle = p.dark;
      ctx.lineWidth = 1;
      ctx.stroke();

      ctx.fillStyle = "#09090b";
      ctx.beginPath();
      ctx.ellipse(ex + 1, ey, CELL * 0.032, CELL * 0.085, 0, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(ex - 1.5, ey - 1.5, 1.4, 0, Math.PI * 2);
      ctx.fill();
    }

    ctx.restore();
  }

  function draw() {
    drawBoard();
    drawFruit();
    drawSerpent();
  }

  function loop(timestamp) {
    if (!lastTime) lastTime = timestamp;
    const delta = timestamp - lastTime;
    lastTime = timestamp;
    animTime = timestamp;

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

components.html(snake_game_html, height=800, scrolling=False)
