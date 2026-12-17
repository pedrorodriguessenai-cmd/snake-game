from textwrap import dedent
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="GUERRILHA DO MUFASA",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    dedent(
        """
        <style>
            .block-container {
                padding-top: 0.35rem;
                padding-bottom: 0.35rem;
                padding-left: 0.35rem;
                padding-right: 0.35rem;
                max-width: 1120px;
                margin: 0 auto;
            }
            #MainMenu, footer, header {
                visibility: hidden;
            }
            iframe[title="streamlit.components.v1.html"] {
                width: 100% !important;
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
      input, textarea {
        user-select: text;
        -webkit-user-select: text;
      }
      html, body {
        margin: 0;
        padding: 0;
        width: 100%;
        background: transparent;
        font-family: 'Segoe UI', Roboto, -apple-system, Arial, sans-serif;
        overflow-x: hidden;
      }
      body {
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 2px 4px;
      }
      .game-box {
        position: relative;
        width: 100%;
        max-width: 960px;
        height: 600px;
        border-radius: 14px;
        overflow: hidden;
        background: #0b1120;
        box-shadow: 0 14px 36px rgba(0, 0, 0, 0.5);
        border: 2px solid #1e293b;
        transition: max-width 0.2s ease, height 0.2s ease;
      }
      /* Ajuste exato para iPhone 13 e celulares em pé */
      .game-box.screen-mobile-portrait {
        max-width: 100%;
        width: 100%;
        height: 600px;
      }
      /* Ajuste para celular deitado */
      .game-box.screen-mobile-landscape {
        max-width: 100%;
        width: 100%;
        height: 340px;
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
        top: 10px;
        left: 10px;
        color: #f8fafc;
        font-size: 12px;
        font-weight: 700;
        background: rgba(15, 23, 42, 0.72);
        backdrop-filter: blur(4px);
        padding: 7px 10px;
        border-radius: 10px;
        pointer-events: none;
        line-height: 1.45;
        border: 1px solid rgba(148, 163, 184, 0.2);
        z-index: 5;
      }
      .nitro-tag {
        color: #fde047;
        text-shadow: 0 0 10px rgba(250, 204, 21, 0.95);
      }
      .leaderboard {
        position: absolute;
        top: 10px;
        right: 10px;
        color: #e2e8f0;
        font-size: 11px;
        background: rgba(15, 23, 42, 0.72);
        backdrop-filter: blur(4px);
        padding: 7px 10px;
        border-radius: 10px;
        min-width: 116px;
        pointer-events: none;
        line-height: 1.4;
        border: 1px solid rgba(148, 163, 184, 0.2);
        z-index: 5;
      }
      .leaderboard b {
        color: #38bdf8;
      }
      .music-bar {
        position: absolute;
        top: 10px;
        left: 50%;
        transform: translateX(-50%);
        display: flex;
        align-items: center;
        gap: 6px;
        background: rgba(15, 23, 42, 0.88);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(148, 163, 184, 0.32);
        border-radius: 999px;
        padding: 4px 10px;
        z-index: 16;
        max-width: calc(100% - 20px);
      }
      .music-bar.disabled-mode {
        display: none;
      }
      .music-btn {
        background: transparent;
        border: none;
        color: #f8fafc;
        font-size: 11px;
        font-weight: 700;
        cursor: pointer;
        padding: 2px 4px;
        white-space: nowrap;
      }
      .music-disable-btn {
        background: rgba(248, 113, 113, 0.2);
        border: 1px solid rgba(248, 113, 113, 0.5);
        color: #fca5a5;
        font-size: 10px;
        font-weight: 700;
        border-radius: 999px;
        cursor: pointer;
        padding: 2px 7px;
        white-space: nowrap;
      }
      /* Player compacto visível para o Safari/iPhone 13 liberar o áudio */
      .yt-drawer {
        position: absolute;
        top: 48px;
        left: 50%;
        transform: translateX(-50%);
        width: 240px;
        background: rgba(2, 6, 23, 0.94);
        border: 1px solid #334155;
        border-radius: 10px;
        padding: 6px;
        z-index: 16;
        display: none;
        box-shadow: 0 10px 26px rgba(0, 0, 0, 0.65);
      }
      .yt-drawer.open {
        display: block;
      }
      .yt-drawer iframe {
        width: 100%;
        height: 128px;
        border: none;
        border-radius: 6px;
        display: block;
      }
      .yt-drawer-hint {
        color: #cbd5e1;
        font-size: 10px;
        text-align: center;
        margin-top: 4px;
        line-height: 1.25;
      }
      .kill-popup {
        position: absolute;
        top: 108px;
        left: 50%;
        transform: translateX(-50%) translateY(6px);
        background: rgba(22, 163, 74, 0.92);
        color: #ffffff;
        font-size: 15px;
        font-weight: 900;
        letter-spacing: 0.5px;
        padding: 6px 16px;
        border-radius: 999px;
        border: 2px solid #bbf7d0;
        box-shadow: 0 6px 20px rgba(34, 197, 94, 0.5);
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.2s ease, transform 0.2s ease;
        z-index: 12;
      }
      .kill-popup.show {
        opacity: 1;
        transform: translateX(-50%) translateY(0px);
      }
      .overlay {
        position: absolute;
        inset: 0;
        background: rgba(2, 6, 23, 0.84);
        backdrop-filter: blur(4px);
        display: flex;
        align-items: center;
        justify-content: center;
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.22s ease;
        padding: 10px;
        z-index: 20;
      }
      .overlay.show {
        opacity: 1;
        pointer-events: all;
      }
      .modal {
        background: #0f172a;
        color: #f8fafc;
        padding: 14px 16px;
        border-radius: 16px;
        text-align: center;
        width: 100%;
        max-width: 400px;
        max-height: 98%;
        overflow-y: auto;
        -webkit-overflow-scrolling: touch;
        border: 1px solid #334155;
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.65);
      }
      .title-3d {
        margin: 0 0 6px;
        font-size: 20px;
        font-weight: 900;
        letter-spacing: 0.6px;
        text-transform: uppercase;
        color: #f8fafc;
        text-shadow:
          0 1px 0 #cbd5e1,
          0 2px 0 #94a3b8,
          0 3px 0 #64748b,
          0 4px 0 #475569,
          0 5px 0 #334155,
          0 8px 14px rgba(0, 0, 0, 0.75);
      }
      .menu-sub {
        margin: 0 0 8px;
        font-size: 12px;
        color: #94a3b8;
      }
      .preview-box {
        display: flex;
        align-items: center;
        justify-content: center;
        background: rgba(2, 6, 23, 0.65);
        border: 1px solid #1e293b;
        border-radius: 12px;
        padding: 4px;
        margin-bottom: 8px;
      }
      #snakePreviewCanvas {
        width: 184px;
        height: 70px;
        display: block;
        cursor: default;
      }
      .menu-group {
        text-align: left;
        margin-bottom: 8px;
      }
      .menu-group label {
        display: block;
        font-size: 11.5px;
        font-weight: 700;
        color: #cbd5e1;
        margin-bottom: 3px;
      }
      .menu-group input[type="text"] {
        width: 100%;
        padding: 8px 11px;
        border-radius: 10px;
        border: 1px solid #475569;
        background: #1e293b;
        color: #f8fafc;
        font-size: 15px;
        font-weight: 600;
        outline: none;
      }
      .menu-group input[type="text"]:focus {
        border-color: #38bdf8;
      }
      .color-swatches {
        display: grid;
        grid-template-columns: repeat(6, 1fr);
        gap: 6px;
      }
      .swatch-btn {
        height: 30px;
        border-radius: 10px;
        border: 2px solid rgba(255, 255, 255, 0.22);
        cursor: pointer;
        padding: 0;
      }
      .swatch-btn.active {
        border-color: #ffffff;
        box-shadow: 0 0 0 2px #38bdf8, 0 0 14px rgba(56, 189, 248, 0.75);
      }
      .menu-group select {
        width: 100%;
        padding: 8px 10px;
        border-radius: 10px;
        border: 1px solid #475569;
        background: #1e293b;
        color: #f8fafc;
        font-size: 13.5px;
        font-weight: 600;
        cursor: pointer;
        outline: none;
      }
      .btn-primary {
        margin-top: 6px;
        width: 100%;
        padding: 11px 16px;
        border: none;
        border-radius: 10px;
        background: linear-gradient(135deg, #22c55e, #16a34a);
        color: #052e16;
        font-size: 15.5px;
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
        font-size: 13.5px;
        font-weight: 700;
        cursor: pointer;
      }
      .over-title {
        color: #f87171 !important;
        font-size: 19px !important;
      }
      .modal p {
        margin: 6px 0;
        font-size: 15px;
      }

      /* Joystick à DIREITA e Nitro à ESQUERDA */
      .in-game-mobile {
        display: none;
        position: absolute;
        inset: 0;
        pointer-events: none;
        z-index: 10;
      }
      .in-game-mobile.enabled {
        display: block;
      }
      .mobile-nitro-btn {
        position: absolute;
        left: 16px;
        bottom: 20px;
        width: 74px;
        height: 74px;
        border-radius: 50%;
        border: 2px solid #fef08a;
        background: radial-gradient(circle at 35% 30%, #fde047, #f59e0b);
        color: #111827;
        font-size: 12px;
        font-weight: 900;
        cursor: pointer;
        box-shadow: 0 6px 20px rgba(245, 158, 11, 0.45);
        touch-action: none;
        pointer-events: all;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        line-height: 1.1;
      }
      .mobile-nitro-btn:active {
        transform: scale(0.94);
      }
      .joy-zone {
        position: absolute;
        right: 14px;
        bottom: 14px;
        width: 106px;
        height: 106px;
        border-radius: 50%;
        background: rgba(15, 23, 42, 0.58);
        border: 2px solid rgba(226, 232, 240, 0.35);
        box-shadow: inset 0 0 16px rgba(0, 0, 0, 0.5);
        touch-action: none;
        pointer-events: all;
      }
      .joy-knob {
        position: absolute;
        width: 42px;
        height: 42px;
        left: 50%;
        top: 50%;
        margin-left: -21px;
        margin-top: -21px;
        border-radius: 50%;
        background: radial-gradient(circle at 35% 30%, #ffffff, #38bdf8);
        border: 2px solid #e0f2fe;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.45);
        pointer-events: none;
        transform: translate(0px, 0px);
      }
      .hint {
        margin-top: 6px;
        font-size: 11.5px;
        color: #94a3b8;
        text-align: center;
        padding: 0 6px;
      }

      @media (max-width: 640px) {
        .music-bar {
          top: auto;
          bottom: 108px;
          left: 50%;
          transform: translateX(-50%);
        }
        .yt-drawer {
          top: auto;
          bottom: 144px;
          width: 224px;
        }
      }
    </style>
    """
)

BODY_BLOCK = dedent(
    """
    <body>
      <div class="game-box" id="gameBox">
        <canvas id="gameCanvas" tabindex="0"></canvas>
        <div class="hud">
          Tamanho: <span id="lenVal">0</span><br>
          Abates: <span id="killVal">0</span><br>
          Recorde: <span id="hiVal">0</span><br>
          <span id="nitroStatus"></span>
        </div>

        <div class="music-bar" id="musicBar">
          <button type="button" class="music-btn" id="musicToggleBtn">🎵 Need Me: Abrir/Tocar</button>
          <button type="button" class="music-disable-btn" id="musicDisableBtn" title="Desabilitar música">✕ Off</button>
        </div>

        <div class="yt-drawer" id="ytDrawer">
          <iframe
            id="ytMusicFrame"
            src="https://www.youtube.com/embed/QlFyRBqtLmQ?enablejsapi=1&playsinline=1&loop=1&playlist=QlFyRBqtLmQ"
            allow="autoplay; encrypted-media; picture-in-picture"
            playsinline
            referrerpolicy="strict-origin-when-cross-origin"
          ></iframe>
          <div class="yt-drawer-hint">No iPhone, dê Play no vídeo acima para liberar o som</div>
        </div>

        <div class="leaderboard" id="board"></div>
        <div class="kill-popup" id="abatePopup">+1 abate</div>

        <div class="in-game-mobile" id="inGameMobile">
          <button type="button" class="mobile-nitro-btn" id="mobileNitroBtn">
            <span>⚡</span>
            <span>NITRO</span>
          </button>
          <div class="joy-zone" id="joyZone" aria-label="Joystick">
            <div class="joy-knob" id="joyKnob"></div>
          </div>
        </div>

        <div class="overlay show" id="menuOverlay">
          <div class="modal">
            <h2 class="title-3d">🐍 GUERRILHA DO MUFASA</h2>
            <p class="menu-sub">Escolha seu nick, a cor da cobra e configure a partida</p>

            <div class="preview-box">
              <canvas id="snakePreviewCanvas" width="184" height="70"></canvas>
            </div>

            <div class="menu-group">
              <label for="menuNick">🏷️ Seu Nick</label>
              <input type="text" id="menuNick" maxlength="16" placeholder="Ex: Mufasa" value="Mufasa" />
            </div>

            <div class="menu-group">
              <label>🎨 Cores Animadas e Brilhantes da Cobra</label>
              <div class="color-swatches" id="colorSwatches">
                <button type="button" class="swatch-btn active" data-color="neon_green" style="background:#39ff14" title="Verde Neon"></button>
                <button type="button" class="swatch-btn" data-color="electric_cyan" style="background:#00f5ff" title="Ciano Elétrico"></button>
                <button type="button" class="swatch-btn" data-color="hot_pink" style="background:#ff2a85" title="Rosa Choque"></button>
                <button type="button" class="swatch-btn" data-color="sun_yellow" style="background:#ffe600" title="Amarelo Sol"></button>
                <button type="button" class="swatch-btn" data-color="neon_purple" style="background:#b537ff" title="Roxo Neon"></button>
                <button type="button" class="swatch-btn" data-color="bright_orange" style="background:#ff6b00" title="Laranja Brilhante"></button>
                <button type="button" class="swatch-btn" data-color="electric_blue" style="background:#2979ff" title="Azul Elétrico"></button>
                <button type="button" class="swatch-btn" data-color="laser_magenta" style="background:#ff00aa" title="Magenta Laser"></button>
                <button type="button" class="swatch-btn" data-color="vibrant_lime" style="background:#aaff00" title="Limão Vibrante"></button>
                <button type="button" class="swatch-btn" data-color="neon_coral" style="background:#ff4d4d" title="Coral Neon"></button>
                <button type="button" class="swatch-btn" data-color="glow_aqua" style="background:#00ffaa" title="Turquesa Brilho"></button>
                <button type="button" class="swatch-btn" data-color="radiant_gold" style="background:#ffbe0b" title="Ouro Radiante"></button>
              </div>
            </div>

            <div class="menu-group">
              <label for="menuScreenMode">📐 Formato da Tela (PC ou Celular)</label>
              <select id="menuScreenMode">
                <option value="pc">PC — Tela Widescreen Completa</option>
                <option value="mobile_portrait">Celular — Tela Vertical (iPhone 13)</option>
                <option value="mobile_landscape">Celular — Tela Horizontal</option>
              </select>
            </div>

            <div class="menu-group">
              <label for="menuPsyMode">✨ Efeitos Brilhantes & Psicodelia</label>
              <select id="menuPsyMode">
                <option value="psy_neon">Psicodélico Neon (Brilho + Ondas)</option>
                <option value="psy_acid">Ácido Arco-Íris (Cores Pulsantes)</option>
                <option value="clean">Brilho Suave Clássico</option>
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

            <div class="menu-group">
              <label for="menuMusicMode">🎵 Música (Need Me — xaviersobased)</label>
              <select id="menuMusicMode">
                <option value="enabled">Habilitada (Abrir miniplayer)</option>
                <option value="disabled">Desabilitada (Sem música)</option>
              </select>
            </div>

            <div class="menu-group">
              <label for="menuMobileMode">📱 Controles na Tela (Celular)</label>
              <select id="menuMobileMode">
                <option value="off">Desligado (Teclado + Mouse)</option>
                <option value="on">Ligado (Nitro à Esquerda + Joystick à Direita)</option>
              </select>
            </div>

            <button type="button" class="btn-primary" id="startBtn">▶ Iniciar Partida</button>
          </div>
        </div>

        <div class="overlay" id="overOverlay">
          <div class="modal">
            <h2 class="over-title">Fim da vida, tente novamente</h2>
            <p>Tamanho final: <b id="finalLen">0</b></p>
            <p>Abates: <b id="finalKills">0</b></p>
            <p>Recorde: <b id="finalHi">0</b></p>
            <button type="button" class="btn-primary" id="restartBtn">↻ Jogar Novamente</button>
            <button type="button" class="btn-secondary" id="openMenuBtn">☰ Voltar ao Menu</button>
          </div>
        </div>
      </div>

      <div class="hint">
        iPhone 13: o modo vertical já ajusta a tela automaticamente. Para som no iOS, toque em <b>Abrir/Tocar</b> e aperte <b>Play</b> no miniplayer.
      </div>
    """
)

SCRIPT_BLOCK = dedent(
    """
    <script>
    (() => {
      const gameBox = document.getElementById("gameBox");
      const canvas = document.getElementById("gameCanvas");
      const ctx = canvas.getContext("2d");
      const previewCanvas = document.getElementById("snakePreviewCanvas");
      const pCtx = previewCanvas.getContext("2d");

      const lenEl = document.getElementById("lenVal");
      const killEl = document.getElementById("killVal");
      const hiEl = document.getElementById("hiVal");
      const nitroEl = document.getElementById("nitroStatus");
      const boardEl = document.getElementById("board");
      const abatePopupEl = document.getElementById("abatePopup");
      const musicBar = document.getElementById("musicBar");
      const ytDrawer = document.getElementById("ytDrawer");
      const musicToggleBtn = document.getElementById("musicToggleBtn");
      const musicDisableBtn = document.getElementById("musicDisableBtn");
      const ytMusicFrame = document.getElementById("ytMusicFrame");

      const menuOverlay = document.getElementById("menuOverlay");
      const overOverlay = document.getElementById("overOverlay");
      const menuNick = document.getElementById("menuNick");
      const menuScreenMode = document.getElementById("menuScreenMode");
      const menuPsyMode = document.getElementById("menuPsyMode");
      const menuBgTheme = document.getElementById("menuBgTheme");
      const menuMusicMode = document.getElementById("menuMusicMode");
      const menuMobileMode = document.getElementById("menuMobileMode");
      const startBtn = document.getElementById("startBtn");
      const restartBtn = document.getElementById("restartBtn");
      const openMenuBtn = document.getElementById("openMenuBtn");

      const finalLenEl = document.getElementById("finalLen");
      const finalKillsEl = document.getElementById("finalKills");
      const finalHiEl = document.getElementById("finalHi");

      const inGameMobile = document.getElementById("inGameMobile");
      const joyZone = document.getElementById("joyZone");
      const joyKnob = document.getElementById("joyKnob");
      const mobileNitroBtn = document.getElementById("mobileNitroBtn");

      const WORLD_R = 1450;
      const BOT_COUNT = 14;
      const MIN_SCORE_FOR_NITRO = 4;
      const BASE_SEGS = 18;
      const STORAGE_KEY = "guerrilha_mufasa_final_v14_hi";
      let highScore = Number(localStorage.getItem(STORAGE_KEY) || 0);
      hiEl.textContent = String(highScore);

      // Detecta iPhone/celular automaticamente ao abrir
      const isIOS = /iPhone|iPad|iPod/i.test(navigator.userAgent);
      const isMobileDevice = isIOS || /Android/i.test(navigator.userAgent) || window.innerWidth <= 640;
      if (isMobileDevice) {
        menuScreenMode.value = window.innerWidth > window.innerHeight ? "mobile_landscape" : "mobile_portrait";
        menuMobileMode.value = "on";
      }

      let musicDisabled = false;
      let ytDrawerOpen = false;
      const YT_URL = "https://www.youtube.com/embed/QlFyRBqtLmQ?enablejsapi=1&playsinline=1&loop=1&playlist=QlFyRBqtLmQ";

      function applyMusicDisabled(disabled) {
        musicDisabled = disabled;
        menuMusicMode.value = disabled ? "disabled" : "enabled";
        musicBar.classList.toggle("disabled-mode", disabled);
        if (disabled) {
          ytDrawerOpen = false;
          ytDrawer.classList.remove("open");
          ytMusicFrame.src = "about:blank";
        } else if (!ytMusicFrame.src || ytMusicFrame.src === "about:blank") {
          ytMusicFrame.src = YT_URL;
        }
      }

      function toggleYtDrawer() {
        if (musicDisabled) return;
        ytDrawerOpen = !ytDrawerOpen;
        ytDrawer.classList.toggle("open", ytDrawerOpen);
        musicToggleBtn.textContent = ytDrawerOpen ? "🎵 Need Me: Esconder" : "🎵 Need Me: Abrir/Tocar";
      }

      menuMusicMode.addEventListener("change", () => {
        applyMusicDisabled(menuMusicMode.value === "disabled");
      });

      musicToggleBtn.addEventListener("click", (e) => {
        e.stopPropagation();
        toggleYtDrawer();
      });

      musicDisableBtn.addEventListener("click", (e) => {
        e.stopPropagation();
        applyMusicDisabled(true);
        focusCanvas();
      });

      const PLAYER_PALETTES = {
        neon_green:    { main: "#39ff14", light: "#8aff70", belly: "#e9d5a1", dark: "#169c00", eye: "#171738", cheek: "#ff2a55", tongue: "#ff1e42", glow: "#39ff14" },
        electric_cyan: { main: "#00f5ff", light: "#7cfaff", belly: "#f0e2c2", dark: "#008b99", eye: "#141e30", cheek: "#ff3b6b", tongue: "#ff2456", glow: "#00f5ff" },
        hot_pink:      { main: "#ff2a85", light: "#ff7cb5", belly: "#f8dfc8", dark: "#9e0047", eye: "#1e1035", cheek: "#ffe600", tongue: "#ff0055", glow: "#ff2a85" },
        sun_yellow:    { main: "#ffe600", light: "#fff37a", belly: "#fff7db", dark: "#b38f00", eye: "#1a1a2e", cheek: "#ff2e36", tongue: "#ff1e2d", glow: "#ffe600" },
        neon_purple:   { main: "#b537ff", light: "#d68aff", belly: "#efe0ff", dark: "#6200b3", eye: "#160d29", cheek: "#00f5ff", tongue: "#ff2a85", glow: "#b537ff" },
        bright_orange: { main: "#ff6b00", light: "#ffa35c", belly: "#ffe3c2", dark: "#a83800", eye: "#1d1226", cheek: "#ffe600", tongue: "#ff1a1a", glow: "#ff6b00" },
        electric_blue: { main: "#2979ff", light: "#7ab0ff", belly: "#dceaff", dark: "#0d3fa8", eye: "#0f172a", cheek: "#ff4081", tongue: "#ff1744", glow: "#448aff" },
        laser_magenta: { main: "#ff00aa", light: "#ff70d0", belly: "#ffd6f2", dark: "#990066", eye: "#1a0b2e", cheek: "#00ffcc", tongue: "#ff0066", glow: "#ff00aa" },
        vibrant_lime:  { main: "#aaff00", light: "#ceff66", belly: "#f0ffd1", dark: "#5c9900", eye: "#16202a", cheek: "#ff3d7f", tongue: "#ff1f5a", glow: "#aaff00" },
        neon_coral:    { main: "#ff4d4d", light: "#ff9494", belly: "#ffe0d6", dark: "#a61c1c", eye: "#1c1226", cheek: "#ffe600", tongue: "#ff0033", glow: "#ff4d4d" },
        glow_aqua:     { main: "#00ffaa", light: "#7affd4", belly: "#dcfce7", dark: "#009966", eye: "#0f172a", cheek: "#ff477e", tongue: "#ff1e56", glow: "#00ffaa" },
        radiant_gold:  { main: "#ffbe0b", light: "#ffd966", belly: "#fff3c4", dark: "#a67300", eye: "#1c162b", cheek: "#ff3366", tongue: "#ff1144", glow: "#ffbe0b" },
      };

      const BG_THEMES = {
        abyss:        { bg: "#070d1a", grid: "rgba(56, 189, 248, 0.11)", ring: "#38bdf8" },
        obsidian:     { bg: "#0b0d10", grid: "rgba(148, 163, 184, 0.11)", ring: "#f87171" },
        forest:       { bg: "#071610", grid: "rgba(52, 211, 153, 0.11)", ring: "#34d399" },
        crimson_void: { bg: "#17070c", grid: "rgba(251, 113, 133, 0.11)", ring: "#fb7185" },
      };

      const BOT_NAMES = [
        "Viper", "CobraX", "Neon", "Sly", "Nagini", "Zara", "Flash", "Kobra",
        "Mamba", "Venom", "Psy", "Rex", "Volt", "Luna"
      ];

      function randomAssortedPalette() {
        const hue = Math.floor(Math.random() * 360);
        const sat = 85 + Math.floor(Math.random() * 15);
        const light = 56 + Math.floor(Math.random() * 14);
        const cheekHue = (hue + 145 + Math.floor(Math.random() * 70)) % 360;
        return {
          main: `hsl(${hue}, ${sat}%, ${light}%)`,
          light: `hsl(${hue}, 100%, ${Math.min(84, light + 18)}%)`,
          belly: `hsl(${(hue + 32) % 360}, 65%, 80%)`,
          dark: `hsl(${hue}, ${sat}%, ${Math.max(24, light - 24)}%)`,
          eye: "#1e1b4b",
          cheek: `hsl(${cheekHue}, 95%, 62%)`,
          tongue: `hsl(${(hue + 180) % 360}, 95%, 58%)`,
          glow: `hsl(${hue}, 100%, 66%)`,
        };
      }

      let selectedColor = "neon_green";
      let selectedBg = "abyss";
      let psyMode = "psy_neon";
      let mobileControlsEnabled = menuMobileMode.value === "on";
      let abatePopupTimer = null;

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
      let mouseDownBoost = false;
      let mouseActive = false;
      let mouseScreenX = 0;
      let mouseScreenY = 0;

      let joyActive = false;
      let joyAngle = 0;
      let mobileNitroHeld = false;

      function syncStreamlitFrameHeight(mode) {
        let vh = 640;
        try {
          if (window.parent && window.parent.innerHeight) vh = window.parent.innerHeight;
        } catch (_) {}

        let boxH = 600;
        if (mode === "mobile_portrait") {
          boxH = Math.max(460, Math.min(620, vh - 96));
        } else if (mode === "mobile_landscape") {
          boxH = Math.max(260, Math.min(390, vh - 60));
        }
        gameBox.style.height = boxH + "px";

        const targetH = boxH + 56;
        try {
          if (window.parent && window.parent.document) {
            const iframes = window.parent.document.querySelectorAll('iframe[title="streamlit.components.v1.html"]');
            iframes.forEach((frame) => {
              if (frame.contentWindow === window) {
                frame.style.height = targetH + "px";
                frame.setAttribute("height", String(targetH));
              }
            });
          }
        } catch (_) {}
      }

      function resize() {
        const mode = menuScreenMode ? menuScreenMode.value : "pc";
        gameBox.classList.remove("screen-mobile-portrait", "screen-mobile-landscape");
        if (mode === "mobile_portrait") {
          gameBox.classList.add("screen-mobile-portrait");
        } else if (mode === "mobile_landscape") {
          gameBox.classList.add("screen-mobile-landscape");
        }
        syncStreamlitFrameHeight(mode);

        canvas.width = Math.max(260, gameBox.clientWidth || 360);
        canvas.height = Math.max(240, gameBox.clientHeight || 560);
      }
      menuScreenMode.addEventListener("change", () => {
        if (menuScreenMode.value !== "pc" && menuMobileMode.value === "off") {
          menuMobileMode.value = "on";
        }
        resize();
      });
      window.addEventListener("resize", resize);
      window.addEventListener("orientationchange", () => setTimeout(resize, 200));
      resize();

      function focusCanvas() {
        try { canvas.focus({ preventScroll: true }); } catch (_) { canvas.focus(); }
      }

      function getCleanNick() {
        const raw = (menuNick.value || "").trim();
        return raw ? raw.slice(0, 16) : "Mufasa";
      }

      function triggerAbatePopup() {
        abatePopupEl.textContent = "+1 abate";
        abatePopupEl.classList.add("show");
        if (abatePopupTimer) clearTimeout(abatePopupTimer);
        abatePopupTimer = setTimeout(() => {
          abatePopupEl.classList.remove("show");
        }, 1250);
      }

      document.querySelectorAll(".swatch-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
          document.querySelectorAll(".swatch-btn").forEach((b) => b.classList.remove("active"));
          btn.classList.add("active");
          selectedColor = btn.dataset.color;
          drawPreviewSnake();
        });
      });

      function psyHue(offset) {
        return ((tickCount * 4 + offset) % 360 + 360) % 360;
      }

      function psyColor(offset, sat, light) {
        return `hsl(${psyHue(offset)}, ${sat || 95}%, ${light || 62}%)`;
      }

      function drawPreviewSnake() {
        psyMode = menuPsyMode.value;
        const pal = PLAYER_PALETTES[selectedColor] || PLAYER_PALETTES.neon_green;
        pCtx.clearRect(0, 0, previewCanvas.width, previewCanvas.height);

        const segs = [];
        for (let i = 0; i < 18; i++) {
          const t = i / 17;
          const x = 140 - i * 6;
          const y = 37 + Math.sin(t * Math.PI * 1.4) * 12;
          segs.push({ x, y });
        }

        const sample = {
          name: getCleanNick(),
          pal,
          angle: Math.atan2(segs[0].y - segs[1].y, segs[0].x - segs[1].x),
          segs,
          radius: 9.5,
          boost: psyMode !== "clean",
        };
        renderSnakeToContext(pCtx, sample, false);
      }

      function makeSnake(x, y, angle, initialScore, pal, name, isPlayer) {
        const segs = [];
        const len = BASE_SEGS + Math.floor(initialScore * 0.85);
        for (let i = 0; i < len; i++) {
          segs.push({ x: x - Math.cos(angle) * i * 5.5, y: y - Math.sin(angle) * i * 5.5 });
        }
        return {
          name,
          isPlayer,
          pal,
          angle,
          segs,
          radius: 11.5,
          score: initialScore,
          boost: false,
          aiTimer: 0,
          nitroDrainAcc: 0,
          hueOffset: Math.floor(Math.random() * 360),
        };
      }

      function spawnFood(x, y, value, color) {
        if (foods.length > 460) return;
        foods.push({
          x,
          y,
          value: value || 1,
          r: value > 1 ? 6.5 : 4.2,
          color: color || `hsl(${Math.floor(Math.random() * 360)}, 95%, 64%)`,
          phase: Math.random() * Math.PI * 2,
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
        const pal = randomAssortedPalette();
        const name = BOT_NAMES[index % BOT_NAMES.length];
        const sc = 8 + Math.floor(Math.random() * 20);
        return makeSnake(Math.cos(a) * d, Math.sin(a) * d, Math.random() * Math.PI * 2, sc, pal, name, false);
      }

      function startMatch() {
        resize();
        selectedBg = menuBgTheme.value;
        psyMode = menuPsyMode.value;
        mobileControlsEnabled = menuMobileMode.value === "on";
        inGameMobile.classList.toggle("enabled", mobileControlsEnabled);
        resetJoystick();
        mobileNitroHeld = false;
        abatePopupEl.classList.remove("show");

        const wantMusic = menuMusicMode.value !== "disabled";
        applyMusicDisabled(!wantMusic);
        if (wantMusic && !ytDrawerOpen) {
          ytDrawerOpen = true;
          ytDrawer.classList.add("open");
          musicToggleBtn.textContent = "🎵 Need Me: Esconder";
        }

        const pal = PLAYER_PALETTES[selectedColor] || PLAYER_PALETTES.neon_green;
        player = makeSnake(0, 0, 0, 10, pal, getCleanNick(), true);
        bots = [];
        for (let i = 0; i < BOT_COUNT; i++) bots.push(spawnBot(i));
        foods = [];
        sparks = [];
        spawnRandomFoods(240);
        kills = 0;
        inMenu = false;
        gameOver = false;
        camX = 0;
        camY = 0;
        lenEl.textContent = String(Math.floor(player.score));
        killEl.textContent = "0";
        nitroEl.textContent = "";
        menuOverlay.classList.remove("show");
        overOverlay.classList.remove("show");
        focusCanvas();
      }

      function showMenu() {
        inMenu = true;
        gameOver = false;
        mobileNitroHeld = false;
        mouseDownBoost = false;
        resetJoystick();
        overOverlay.classList.remove("show");
        menuOverlay.classList.add("show");
        drawPreviewSnake();
      }

      startBtn.addEventListener("click", startMatch);
      restartBtn.addEventListener("click", startMatch);
      openMenuBtn.addEventListener("click", showMenu);
      menuNick.addEventListener("input", drawPreviewSnake);

      function setKey(e, down) {
        if (document.activeElement === menuNick) return;
        const k = (e.key || "").toLowerCase();
        const c = e.code || "";
        const left = k === "arrowleft" || c === "ArrowLeft" || k === "a" || c === "KeyA";
        const right = k === "arrowright" || c === "ArrowRight" || k === "d" || c === "KeyD";
        const boost = k === "arrowup" || c === "ArrowUp" || k === "w" || c === "KeyW" || k === " " || c === "Space";

        if (left || right || boost) {
          e.preventDefault();
          e.stopPropagation();
        }
        if (left) { keys.left = down; if (down) { mouseActive = false; joyActive = false; } }
        if (right) { keys.right = down; if (down) { mouseActive = false; joyActive = false; } }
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

      canvas.addEventListener("mousedown", (e) => {
        if (e.button !== 0) return;
        focusCanvas();
        if (!inMenu && !gameOver) mouseDownBoost = true;
      });
      window.addEventListener("mouseup", () => {
        mouseDownBoost = false;
      });
      canvas.addEventListener("mousemove", (e) => {
        const rect = canvas.getBoundingClientRect();
        mouseScreenX = e.clientX - rect.left;
        mouseScreenY = e.clientY - rect.top;
        mouseActive = true;
      });

      function updateJoystick(clientX, clientY) {
        const rect = joyZone.getBoundingClientRect();
        const cx = rect.left + rect.width / 2;
        const cy = rect.top + rect.height / 2;
        const maxR = rect.width * 0.36;

        const dx = clientX - cx;
        const dy = clientY - cy;
        const dist = Math.hypot(dx, dy);

        if (dist > 4) {
          joyAngle = Math.atan2(dy, dx);
          joyActive = true;
          mouseActive = false;
          keys.left = false;
          keys.right = false;
        }

        const clamped = Math.min(dist, maxR);
        const kx = dist > 0.001 ? (dx / dist) * clamped : 0;
        const ky = dist > 0.001 ? (dy / dist) * clamped : 0;
        joyKnob.style.transform = `translate(${kx.toFixed(1)}px, ${ky.toFixed(1)}px)`;
      }

      function resetJoystick() {
        joyActive = false;
        joyKnob.style.transform = "translate(0px, 0px)";
      }

      joyZone.addEventListener("pointerdown", (e) => {
        e.preventDefault();
        e.stopPropagation();
        focusCanvas();
        joyZone.setPointerCapture(e.pointerId);
        updateJoystick(e.clientX, e.clientY);
      });
      joyZone.addEventListener("pointermove", (e) => {
        if (!joyZone.hasPointerCapture(e.pointerId)) return;
        e.preventDefault();
        e.stopPropagation();
        updateJoystick(e.clientX, e.clientY);
      });
      joyZone.addEventListener("pointerup", (e) => {
        if (joyZone.hasPointerCapture(e.pointerId)) joyZone.releasePointerCapture(e.pointerId);
        resetJoystick();
      });
      joyZone.addEventListener("pointercancel", resetJoystick);

      mobileNitroBtn.addEventListener("pointerdown", (e) => {
        e.preventDefault();
        e.stopPropagation();
        focusCanvas();
        mobileNitroBtn.setPointerCapture(e.pointerId);
        mobileNitroHeld = true;
      });
      mobileNitroBtn.addEventListener("pointerup", (e) => {
        if (mobileNitroBtn.hasPointerCapture(e.pointerId)) mobileNitroBtn.releasePointerCapture(e.pointerId);
        mobileNitroHeld = false;
      });
      mobileNitroBtn.addEventListener("pointercancel", () => {
        mobileNitroHeld = false;
      });

      function dropFoodFromSnake(s) {
        const step = Math.max(2, Math.floor(s.segs.length / 26));
        for (let i = 0; i < s.segs.length; i += step) {
          const seg = s.segs[i];
          spawnFood(
            seg.x + (Math.random() - 0.5) * 14,
            seg.y + (Math.random() - 0.5) * 14,
            3,
            psyMode === "psy_acid" ? psyColor(i * 18, 98, 65) : s.pal.light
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
        if (!tail || sparks.length > 120) return;
        for (let i = 0; i < 3; i++) {
          const spread = (Math.random() - 0.5) * 1.35;
          const spd = 1.4 + Math.random() * 2.4;
          const backAngle = s.angle + Math.PI + spread;
          sparks.push({
            x: tail.x + (Math.random() - 0.5) * s.radius,
            y: tail.y + (Math.random() - 0.5) * s.radius,
            vx: Math.cos(backAngle) * spd,
            vy: Math.sin(backAngle) * spd,
            life: 1,
            color: psyMode === "psy_acid" ? psyColor(i * 95 + tickCount * 6, 100, 65) : (i % 2 === 0 ? "#fef08a" : s.pal.light),
          });
        }
      }

      function updateSnake(s, isBot) {
        if (s.isPlayer) {
          if (keys.left) s.angle -= 0.088;
          if (keys.right) s.angle += 0.088;

          if (joyActive && !keys.left && !keys.right) {
            const diff = normalizeAngle(joyAngle - s.angle);
            s.angle += Math.max(-0.1, Math.min(0.1, diff));
          } else if (mouseActive && !keys.left && !keys.right) {
            const cx = canvas.width / 2;
            const cy = canvas.height / 2;
            const desired = Math.atan2(mouseScreenY - cy, mouseScreenX - cx);
            const diff = normalizeAngle(desired - s.angle);
            s.angle += Math.max(-0.098, Math.min(0.098, diff));
          }

          const wantsBoost = keys.boost || mouseDownBoost || (mobileControlsEnabled && mobileNitroHeld);
          s.boost = wantsBoost && s.score > MIN_SCORE_FOR_NITRO;

          if (s.boost) {
            s.score = Math.max(MIN_SCORE_FOR_NITRO, s.score - 0.14);
            s.nitroDrainAcc += 0.14;
            if (s.nitroDrainAcc >= 1.5) {
              s.nitroDrainAcc = 0;
              const tail = s.segs[s.segs.length - 1];
              if (tail) spawnFood(tail.x, tail.y, 1, s.pal.light);
            }
          } else {
            s.nitroDrainAcc = 0;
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

        const speed = s.boost ? 4.75 : 2.75;
        const head = s.segs[0];
        const nx = head.x + Math.cos(s.angle) * speed;
        const ny = head.y + Math.sin(s.angle) * speed;

        s.segs.unshift({ x: nx, y: ny });

        const desiredSegs = Math.max(10, Math.floor(BASE_SEGS + s.score * 0.85));
        while (s.segs.length > desiredSegs) s.segs.pop();

        s.radius = Math.min(18, 10.5 + Math.min(s.score, 120) * 0.035);

        if (s.boost) emitNitroSparks(s);

        for (let i = foods.length - 1; i >= 0; i--) {
          const f = foods[i];
          const dx = nx - f.x;
          const dy = ny - f.y;
          const hitR = s.radius + f.r + 3;
          if (dx * dx + dy * dy < hitR * hitR) {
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
          const maxHitDist = player.radius + b.radius - 3;
          const maxSq = maxHitDist * maxHitDist;
          for (let i = 2; i < b.segs.length; i += 2) {
            const seg = b.segs[i];
            const dx = pHead.x - seg.x;
            const dy = pHead.y - seg.y;
            if (dx * dx + dy * dy < maxSq) {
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
            const maxHitDist = b.radius + player.radius - 3;
            const maxSq = maxHitDist * maxHitDist;
            for (let i = 2; i < player.segs.length; i += 2) {
              const seg = player.segs[i];
              const dx = bh.x - seg.x;
              const dy = bh.y - seg.y;
              if (dx * dx + dy * dy < maxSq) {
                dead = true;
                killedByPlayer = true;
                break;
              }
            }
          }
          if (!dead) {
            for (const other of all) {
              if (other === b || other === player) continue;
              const maxHitDist = b.radius + other.radius - 3;
              const maxSq = maxHitDist * maxHitDist;
              for (let i = 2; i < other.segs.length; i += 3) {
                const seg = other.segs[i];
                const dx = bh.x - seg.x;
                const dy = bh.y - seg.y;
                if (dx * dx + dy * dy < maxSq) {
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
              triggerAbatePopup();
            }
            bots.splice(bi, 1);
            bots.push(spawnBot(Math.floor(Math.random() * 100)));
          }
        }
      }

      function endGame() {
        gameOver = true;
        mobileNitroHeld = false;
        mouseDownBoost = false;
        abatePopupEl.classList.remove("show");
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
          sp.life -= 0.055;
          if (sp.life <= 0) sparks.splice(i, 1);
        }
      }

      function renderSnakeToContext(targetCtx, s, showNickAboveHead) {
        if (!s || !s.segs.length) return;
        targetCtx.save();
        targetCtx.lineCap = "round";
        targetCtx.lineJoin = "round";

        const isAcid = psyMode === "psy_acid";
        const isNeon = psyMode === "psy_neon";
        const total = s.segs.length;
        const stride = total > 140 ? 2 : 1;

        if ((isAcid || isNeon || s.boost) && total > 2) {
          targetCtx.save();
          targetCtx.globalAlpha = s.boost ? 0.36 : (isAcid ? 0.25 : 0.18);
          targetCtx.strokeStyle = isAcid ? psyColor((s.hueOffset || 0) + 60, 100, 62) : s.pal.glow;
          targetCtx.lineWidth = s.radius * (s.boost ? 2.9 : 2.5);
          targetCtx.beginPath();
          targetCtx.moveTo(s.segs[0].x, s.segs[0].y);
          for (let i = 2; i < total; i += Math.max(2, stride * 2)) {
            targetCtx.lineTo(s.segs[i].x, s.segs[i].y);
          }
          targetCtx.stroke();
          targetCtx.restore();
        }

        for (let i = total - 1; i >= stride; i -= stride) {
          const p1 = s.segs[i];
          const p2 = s.segs[Math.max(0, i - stride)];
          const neckFactor = i < 4 ? 0.9 - i * 0.03 : 0.8;
          const taper = i < 4 ? neckFactor : Math.max(0.32, neckFactor * (1 - ((i - 3) / Math.max(1, total - 3)) * 0.58));
          const w = s.radius * 2 * taper;

          let bodyCol = s.boost ? s.pal.light : s.pal.main;
          if (isAcid) {
            bodyCol = psyColor((s.hueOffset || 0) + i * 11, 98, s.boost ? 70 : 60);
          } else if (isNeon && s.boost) {
            bodyCol = psyColor(i * 15, 100, 68);
          }

          targetCtx.strokeStyle = bodyCol;
          targetCtx.lineWidth = w;
          targetCtx.beginPath();
          targetCtx.moveTo(p1.x, p1.y);
          targetCtx.lineTo(p2.x, p2.y);
          targetCtx.stroke();

          if (w > 6) {
            targetCtx.strokeStyle = isAcid ? psyColor((s.hueOffset || 0) + i * 11 + 120, 100, 76) : (s.boost ? "#fef9c3" : s.pal.belly);
            targetCtx.globalAlpha = s.boost ? 0.9 : 0.72;
            targetCtx.lineWidth = w * 0.34;
            targetCtx.beginPath();
            targetCtx.moveTo(p1.x, p1.y);
            targetCtx.lineTo(p2.x, p2.y);
            targetCtx.stroke();
            targetCtx.globalAlpha = 1;
          }
        }

        const tail = s.segs[total - 1];
        targetCtx.fillStyle = isAcid ? psyColor((s.hueOffset || 0) + total * 11, 98, 60) : s.pal.main;
        targetCtx.beginPath();
        targetCtx.arc(tail.x, tail.y, s.radius * 0.32, 0, Math.PI * 2);
        targetCtx.fill();

        const h = s.segs[0];
        const pulse = (s.boost || isAcid) ? 1 + Math.sin(tickCount * 0.45) * 0.08 : 1;
        const hr = s.radius * 1.18 * pulse;

        targetCtx.save();
        targetCtx.translate(h.x, h.y);
        targetCtx.rotate(s.angle);

        if (s.boost || isNeon || isAcid) {
          targetCtx.strokeStyle = isAcid ? psyColor(0, 100, 70) : "#fde047";
          targetCtx.globalAlpha = s.boost ? 0.75 : 0.42;
          targetCtx.lineWidth = 3;
          targetCtx.beginPath();
          targetCtx.arc(0, 0, hr * 1.32, 0, Math.PI * 2);
          targetCtx.stroke();
          targetCtx.globalAlpha = 1;
        }

        const tongueWave = Math.sin(tickCount * 0.16);
        if (tongueWave > -0.25) {
          const ext = hr * (0.95 + Math.max(0, tongueWave) * 0.45);
          targetCtx.strokeStyle = isAcid ? psyColor(180, 100, 62) : s.pal.tongue;
          targetCtx.lineWidth = Math.max(2.2, hr * 0.14);
          targetCtx.beginPath();
          targetCtx.moveTo(hr * 0.85, hr * 0.12);
          targetCtx.lineTo(hr * 0.85 + ext, hr * 0.22);
          targetCtx.lineTo(hr * 0.85 + ext + 6, hr * 0.1);
          targetCtx.moveTo(hr * 0.85 + ext, hr * 0.22);
          targetCtx.lineTo(hr * 0.85 + ext + 6, hr * 0.36);
          targetCtx.stroke();
        }

        targetCtx.fillStyle = "#ffffff";
        for (const side of [-1, 1]) {
          targetCtx.beginPath();
          targetCtx.moveTo(hr * 0.78, side * hr * 0.24);
          targetCtx.lineTo(hr * 0.94, side * hr * 0.18);
          targetCtx.lineTo(hr * 0.84, side * hr * 0.32);
          targetCtx.closePath();
          targetCtx.fill();
        }

        targetCtx.fillStyle = isAcid ? psyColor(s.hueOffset || 0, 98, 62) : (s.boost ? s.pal.light : s.pal.main);
        targetCtx.beginPath();
        targetCtx.ellipse(hr * 0.1, 0, hr * 1.15, hr * 0.96, 0, 0, Math.PI * 2);
        targetCtx.fill();

        for (const side of [-1, 1]) {
          const ex = hr * 0.22;
          const ey = side * hr * 0.42;

          targetCtx.fillStyle = isAcid ? psyColor(90, 100, 62) : s.pal.cheek;
          targetCtx.beginPath();
          targetCtx.arc(ex - hr * 0.08, ey + side * hr * 0.22, hr * 0.24, 0, Math.PI * 2);
          targetCtx.fill();

          targetCtx.fillStyle = s.pal.eye;
          targetCtx.beginPath();
          targetCtx.arc(ex + hr * 0.14, ey, hr * 0.24, 0, Math.PI * 2);
          targetCtx.fill();
        }

        targetCtx.restore();

        if (showNickAboveHead && s.name) {
          targetCtx.save();
          targetCtx.font = "800 12px 'Segoe UI', Roboto, Arial, sans-serif";
          targetCtx.textAlign = "center";
          targetCtx.textBaseline = "bottom";
          const labelY = h.y - hr - 8;
          targetCtx.lineWidth = 3.5;
          targetCtx.strokeStyle = "rgba(2, 6, 23, 0.85)";
          targetCtx.strokeText(s.name, h.x, labelY);
          targetCtx.fillStyle = s.isPlayer ? "#ffffff" : "#e2e8f0";
          targetCtx.fillText(s.name, h.x, labelY);
          targetCtx.restore();
        }

        targetCtx.restore();
      }

      function drawSnake(s) {
        renderSnakeToContext(ctx, s, true);
      }

      function drawWorld() {
        const theme = BG_THEMES[selectedBg] || BG_THEMES.abyss;
        const isAcid = psyMode === "psy_acid";
        const isNeon = psyMode === "psy_neon";

        ctx.fillStyle = theme.bg;
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        if (isAcid || isNeon) {
          const pulseAlpha = 0.08 + Math.sin(tickCount * 0.06) * 0.04;
          ctx.fillStyle = isAcid ? `hsla(${psyHue(0)}, 100%, 55%, ${pulseAlpha})` : `hsla(${psyHue(200)}, 90%, 55%, ${pulseAlpha * 0.7})`;
          ctx.fillRect(0, 0, canvas.width, canvas.height);
        }

        ctx.save();
        ctx.translate(canvas.width / 2 - camX, canvas.height / 2 - camY);

        const step = 60;
        const startX = Math.floor((camX - canvas.width / 2) / step) * step;
        const startY = Math.floor((camY - canvas.height / 2) / step) * step;
        ctx.strokeStyle = isAcid ? `hsla(${psyHue(40)}, 95%, 60%, 0.16)` : theme.grid;
        ctx.lineWidth = 1;
        for (let x = startX; x < camX + canvas.width / 2 + step; x += step) {
          ctx.beginPath(); ctx.moveTo(x, camY - canvas.height / 2); ctx.lineTo(x, camY + canvas.height / 2); ctx.stroke();
        }
        for (let y = startY; y < camY + canvas.height / 2 + step; y += step) {
          ctx.beginPath(); ctx.moveTo(camX - canvas.width / 2, y); ctx.lineTo(camX + canvas.width / 2, y); ctx.stroke();
        }

        ctx.strokeStyle = isAcid ? psyColor(0, 100, 62) : theme.ring;
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.arc(0, 0, WORLD_R, 0, Math.PI * 2);
        ctx.stroke();

        for (const f of foods) {
          const glowR = f.r * (1.75 + Math.sin(tickCount * 0.12 + (f.phase || 0)) * 0.35);
          const col = isAcid ? psyColor((f.phase || 0) * 60, 100, 65) : f.color;

          ctx.globalAlpha = 0.25;
          ctx.fillStyle = col;
          ctx.beginPath();
          ctx.arc(f.x, f.y, glowR, 0, Math.PI * 2);
          ctx.fill();

          ctx.globalAlpha = 1;
          ctx.beginPath();
          ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
          ctx.fill();
        }

        for (const sp of sparks) {
          ctx.globalAlpha = Math.max(0, sp.life);
          ctx.fillStyle = sp.color;
          ctx.beginPath();
          ctx.arc(sp.x, sp.y, 4.8 * sp.life + 1, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.globalAlpha = 1;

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
          if (foods.length < 220) spawnRandomFoods(24);
          camX += (player.segs[0].x - camX) * 0.14;
          camY += (player.segs[0].y - camY) * 0.14;
          updateHud();
        } else if (inMenu) {
          selectedBg = menuBgTheme.value;
          psyMode = menuPsyMode.value;
          if (tickCount % 3 === 0) drawPreviewSnake();
        }
        drawWorld();
        requestAnimationFrame(loop);
      }

      drawPreviewSnake();
      requestAnimationFrame(loop);
    })();
    </script>
    </body>
    """
)

FULL_HTML = (
    "<!DOCTYPE html><html lang='pt-BR'><head><meta charset='UTF-8'/>"
    "<meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'/>"
    + STYLE_BLOCK
    + BODY_BLOCK
    + SCRIPT_BLOCK
    + "</html>"
)

components.html(FULL_HTML, height=660, scrolling=False)
