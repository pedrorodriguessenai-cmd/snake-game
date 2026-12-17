import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Google Snake - Streamlit",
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
    cursor: pointer;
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
    <label for="snakeColorSelect">🐍 Cor da Cobrinha</label>
    <select id="snakeColorSelect">
      <option value="blue">Azul Google</option>
      <option value="emerald">Verde Esmeralda</option>
      <option value="crimson">Vermelha</option>
      <option value="purple">Roxa</option>
      <option value="amber">Laranja</option>
      <option value="rose">Rosa</option>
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
  ⌨️ Use <b>W A S D</b> ou <b>Setinhas (↑ ↓ ← →)</b> — ou mova o mouse / deslize no celular.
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

  // Paletas elegantes e suaves no estilo Google Snake
  const SNAKE_PALETTES = {
    blue:    { head: "#4674e9", body: "#4e7cf6", highlight: "#7da2ff", shadow: "#3258bd", pupil: "#162447" },
    emerald: { head: "#16a34a", body: "#22c55e", highlight: "#6ee7b7", shadow: "#15803d", pupil: "#052e16" },
    crimson: { head: "#dc2626", body: "#ef4444", highlight: "#fca5a5", shadow: "#b91c1c", pupil: "#450a0a" },
    purple:  { head: "#7c3aed", body: "#8b5cf6", highlight: "#c4b5fd", shadow: "#6d28d9", pupil: "#2e1065" },
    amber:   { head: "#ea580c", body: "#f97316", highlight: "#fdba74", shadow: "#c2410c", pupil: "#431407" },
    rose:    { head: "#db2777", body: "#ec4899", highlight: "#f9a8d4", shadow: "#be185d", pupil: "#500724" },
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

  const STORAGE_KEY = "google_snake_clean_highscore_v3";
  const PREFS_KEY = "google_snake_clean_prefs_v3";

  let highScore = Number(localStorage.getItem(STORAGE_KEY) || 0);
  highScoreEl.textContent = highScore;

  let prefs = {
    snakeColor: "blue",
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
  let dirQueue = [];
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

  function focusGame() {
    try {
      canvas.focus({ preventScroll: true });
    } catch (_) {
      canvas.focus();
    }
  }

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
