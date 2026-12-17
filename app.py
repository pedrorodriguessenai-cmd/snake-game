import base64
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
                padding-top: 0.25rem;
                padding-bottom: 0.25rem;
                padding-left: 0.25rem;
                padding-right: 0.25rem;
                max-width: 1120px;
                margin: 0 auto;
            }
            #MainMenu, footer, header {
                visibility: hidden;
            }
            div[data-testid="stSelectbox"] {
                max-width: 420px;
                margin: 0 auto 0.25rem auto;
            }
        </style>
        """
    ),
    unsafe_allow_html=True,
)

tela_selecionada = st.selectbox(
    "📐 Tamanho da tela (PC ou Celular)",
    options=["PC", "Celular (Vertical)", "Celular (Horizontal)"],
    index=0,
    key="seletor_tela_mufasa",
)

if tela_selecionada == "Celular (Vertical)":
    box_max_w = "390px"
    box_h = 560
    iframe_h = 580
    default_mobile_controls = "on"
elif tela_selecionada == "Celular (Horizontal)":
    box_max_w = "100%"
    box_h = 310
    iframe_h = 330
    default_mobile_controls = "on"
else:
    box_max_w = "960px"
    box_h = 600
    iframe_h = 635
    default_mobile_controls = "off"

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
        height: 100%;
        background: transparent;
        font-family: 'Segoe UI', Roboto, -apple-system, Arial, sans-serif;
        overflow: hidden;
      }
      body {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: flex-start;
      }
      .game-box {
        position: relative;
        width: 100%;
        max-width: __BOX_MAX_W__;
        height: __BOX_H__px;
        border-radius: 12px;
        overflow: hidden;
        background: #0b1120;
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.5);
        border: 2px solid #1e293b;
        transform: translateZ(0);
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
        top: 8px;
        left: 8px;
        color: #f8fafc;
        font-size: 11.5px;
        font-weight: 700;
        background: rgba(15, 23, 42, 0.82);
        padding: 6px 9px;
        border-radius: 9px;
        pointer-events: none;
        line-height: 1.4;
        border: 1px solid rgba(148, 163, 184, 0.2);
        z-index: 5;
      }
      .nitro-tag {
        color: #fde047;
        text-shadow: 0 0 8px rgba(250, 204, 21, 0.85);
      }
      .leaderboard {
        position: absolute;
        top: 8px;
        right: 8px;
        color: #e2e8f0;
        font-size: 10.5px;
        background: rgba(15, 23, 42, 0.82);
        padding: 6px 9px;
        border-radius: 9px;
        min-width: 104px;
        pointer-events: none;
        line-height: 1.35;
        border: 1px solid rgba(148, 163, 184, 0.2);
        z-index: 5;
      }
      .leaderboard b {
        color: #38bdf8;
      }
      .music-bar {
        position: absolute;
        top: 8px;
        left: 50%;
        transform: translateX(-50%);
        display: flex;
        align-items: center;
        gap: 5px;
        background: rgba(15, 23, 42, 0.92);
        border: 1px solid rgba(148, 163, 184, 0.35);
        border-radius: 999px;
        padding: 4px 10px;
        z-index: 16;
        max-width: calc(100% - 16px);
      }
      .music-bar.disabled-mode {
        display: none;
      }
      .music-btn {
        background: transparent;
        border: none;
        color: #f8fafc;
        font-size: 11px;
        font-weight: 800;
        cursor: pointer;
        padding: 2px 4px;
        white-space: nowrap;
        touch-action: manipulation;
      }
      .music-disable-btn {
        background: rgba(248, 113, 113, 0.22);
        border: 1px solid rgba(248, 113, 113, 0.5);
        color: #fca5a5;
        font-size: 10px;
        font-weight: 700;
        border-radius: 999px;
        cursor: pointer;
        padding: 2px 6px;
        white-space: nowrap;
        touch-action: manipulation;
      }
      .yt-mini {
        width: 1px;
        height: 1px;
        opacity: 0.001;
        position: absolute;
        bottom: 0;
        left: 0;
        border: none;
        pointer-events: none;
        z-index: 1;
      }
      .kill-popup {
        position: absolute;
        top: 52px;
        left: 50%;
        transform: translateX(-50%) translateY(6px);
        background: rgba(22, 163, 74, 0.94);
        color: #ffffff;
        font-size: 14px;
        font-weight: 900;
        letter-spacing: 0.5px;
        padding: 5px 14px;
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
        background: rgba(2, 6, 23, 0.88);
        display: flex;
        align-items: center;
        justify-content: center;
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.2s ease;
        padding: 8px;
        z-index: 20;
      }
      .overlay.show {
        opacity: 1;
        pointer-events: all;
      }
      .modal {
        background: #0f172a;
        color: #f8fafc;
        padding: 12px 14px;
        border-radius: 14px;
        text-align: center;
        width: 100%;
        max-width: 370px;
        max-height: 98%;
        overflow-y: auto;
        -webkit-overflow-scrolling: touch;
        border: 1px solid #334155;
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.65);
      }
      .title-3d {
        margin: 0 0 5px;
        font-size: 18px;
        font-weight: 900;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        color: #f8fafc;
        text-shadow: 0 3px 0 #475569, 0 6px 12px rgba(0, 0, 0, 0.7);
      }
      .menu-sub {
        margin: 0 0 6px;
        font-size: 11px;
        color: #94a3b8;
      }
      .preview-box {
        display: flex;
        align-items: center;
        justify-content: center;
        background: rgba(2, 6, 23, 0.65);
        border: 1px solid #1e293b;
        border-radius: 10px;
        padding: 3px;
        margin-bottom: 6px;
      }
      #snakePreviewCanvas {
        width: 170px;
        height: 58px;
        display: block;
        cursor: default;
      }
      .menu-group {
        text-align: left;
        margin-bottom: 6px;
      }
      .menu-group label {
        display: block;
        font-size: 11px;
        font-weight: 700;
        color: #cbd5e1;
        margin-bottom: 2px;
      }
      .menu-group input[type="text"] {
        width: 100%;
        padding: 6px 10px;
        border-radius: 9px;
        border: 1px solid #475569;
        background: #1e293b;
        color: #f8fafc;
        font-size: 14px;
        font-weight: 600;
        outline: none;
      }
      .menu-group input[type="text"]:focus {
        border-color: #38bdf8;
      }
      .color-swatches {
        display: grid;
        grid-template-columns: repeat(6, 1fr);
        gap: 5px;
      }
      .swatch-btn {
        height: 26px;
        border-radius: 8px;
        border: 2px solid rgba(255, 255, 255, 0.22);
        cursor: pointer;
        padding: 0;
        touch-action: manipulation;
      }
      .swatch-btn.active {
        border-color: #ffffff;
        box-shadow: 0 0 0 2px #38bdf8;
      }
      .menu-group select {
        width: 100%;
        padding: 6px 9px;
        border-radius: 9px;
        border: 1px solid #475569;
        background: #1e293b;
        color: #f8fafc;
        font-size: 12.5px;
        font-weight: 600;
        cursor: pointer;
        outline: none;
      }
      .btn-primary {
        margin-top: 6px;
        width: 100%;
        padding: 10px 14px;
        border: none;
        border-radius: 10px;
        background: linear-gradient(135deg, #22c55e, #16a34a);
        color: #052e16;
        font-size: 14.5px;
        font-weight: 800;
        cursor: pointer;
        box-shadow: 0 4px 16px rgba(34, 197, 94, 0.35);
        touch-action: manipulation;
      }
      .btn-secondary {
        margin-top: 6px;
        width: 100%;
        padding: 9px 14px;
        border: 1px solid #475569;
        border-radius: 10px;
        background: #1e293b;
        color: #e2e8f0;
        font-size: 13px;
        font-weight: 700;
        cursor: pointer;
        touch-action: manipulation;
      }
      .over-title {
        color: #f87171 !important;
        font-size: 18px !important;
      }
      .modal p {
        margin: 5px 0;
        font-size: 14px;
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
        left: 14px;
        bottom: 14px;
        width: 68px;
        height: 68px;
        border-radius: 50%;
        border: 2px solid #fef08a;
        background: radial-gradient(circle at 35% 30%, #fde047, #f59e0b);
        color: #111827;
        font-size: 11px;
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
        right: 12px;
        bottom: 12px;
        width: 96px;
        height: 96px;
        border-radius: 50%;
        background: rgba(15, 23, 42, 0.65);
        border: 2px solid rgba(226, 232, 240, 0.35);
        touch-action: none;
        pointer-events: all;
      }
      .joy-knob {
        position: absolute;
        width: 38px;
        height: 38px;
        left: 50%;
        top: 50%;
        margin-left: -19px;
        margin-top: -19px;
        border-radius: 50%;
        background: radial-gradient(circle at 35% 30%, #ffffff, #38bdf8);
        border: 2px solid #e0f2fe;
        pointer-events: none;
        transform: translate(0px, 0px);
      }
    </style>
    """
).replace("__BOX_MAX_W__", box_max_w).replace("__BOX_H__", str(box_h))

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
          <button type="button" class="music-btn" id="musicToggleBtn">🔊 Som: Tocar</button>
          <button type="button" class="music-disable-btn" id="musicDisableBtn" title="Desabilitar música">✕ Off</button>
        </div>

        <audio id="directAudio" loop preload="auto" playsinline></audio>

        <iframe
          id="ytMusicFrame"
          class="yt-mini"
          src="https://www.youtube.com/embed/QlFyRBqtLmQ?enablejsapi=1&playsinline=1&loop=1&playlist=QlFyRBqtLmQ"
          allow="autoplay; encrypted-media; accelerometer; clipboard-write; gyroscope; picture-in-picture"
          playsinline
          referrerpolicy="strict-origin-when-cross-origin"
        ></iframe>

        <iframe
          id="scMusicFrame"
          class="yt-mini"
          src="https://w.soundcloud.com/player/?url=https%3A%2F%2Fsoundcloud.com%2Frareliltracy%2Flil-tracy-sick-youth-prod-horsehead&auto_play=false&loop=true"
          allow="autoplay"
        ></iframe>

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
              <canvas id="snakePreviewCanvas" width="170" height="58"></canvas>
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
              <label for="menuMusicMode">🎵 Música da Partida</label>
              <select id="menuMusicMode">
                <option value="need_me">Need Me — xaviersobased (YouTube)</option>
                <option value="sick_youth_sc">Sick Youth — Lil Tracy (SoundCloud)</option>
                <option value="disabled">Desabilitada (Sem música)</option>
              </select>
            </div>

            <div class="menu-group">
              <label for="menuMobileMode">📱 Controles na Tela</label>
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
    """
)

RAW_JS = (
    "(() => {"
    "  const INITIAL_MOBILE_CONTROLS = '__INITIAL_MOBILE_CONTROLS__';"
    "  const isTouchDevice = ('ontouchstart' in window) || (navigator.maxTouchPoints > 0) || (window.innerWidth <= 768);"
    "  const AUDIO_MP3_URLS = { need_me: '', sick_youth_sc: '' };"
    "  const TRACK_META = {"
    "    need_me: { label: 'Need Me', source: 'youtube', ytId: 'QlFyRBqtLmQ', notes: [220, 261.63, 293.66, 329.63, 392.0, 329.63, 293.66, 261.63], wave: 'triangle' },"
    "    sick_youth_sc: { label: 'Sick Youth', source: 'soundcloud', scUrl: 'https://soundcloud.com/rareliltracy/lil-tracy-sick-youth-prod-horsehead', notes: [196.0, 233.08, 261.63, 311.13, 349.23, 311.13, 261.63, 233.08], wave: 'sawtooth' }"
    "  };"
    "  const gameBox = document.getElementById('gameBox');"
    "  const canvas = document.getElementById('gameCanvas');"
    "  const ctx = canvas.getContext('2d', { alpha: false });"
    "  const previewCanvas = document.getElementById('snakePreviewCanvas');"
    "  const pCtx = previewCanvas.getContext('2d');"
    "  const lenEl = document.getElementById('lenVal');"
    "  const killEl = document.getElementById('killVal');"
    "  const hiEl = document.getElementById('hiVal');"
    "  const nitroEl = document.getElementById('nitroStatus');"
    "  const boardEl = document.getElementById('board');"
    "  const abatePopupEl = document.getElementById('abatePopup');"
    "  const musicBar = document.getElementById('musicBar');"
    "  const musicToggleBtn = document.getElementById('musicToggleBtn');"
    "  const musicDisableBtn = document.getElementById('musicDisableBtn');"
    "  const directAudio = document.getElementById('directAudio');"
    "  const ytMusicFrame = document.getElementById('ytMusicFrame');"
    "  const scMusicFrame = document.getElementById('scMusicFrame');"
    "  const menuOverlay = document.getElementById('menuOverlay');"
    "  const overOverlay = document.getElementById('overOverlay');"
    "  const menuNick = document.getElementById('menuNick');"
    "  const menuPsyMode = document.getElementById('menuPsyMode');"
    "  const menuBgTheme = document.getElementById('menuBgTheme');"
    "  const menuMusicMode = document.getElementById('menuMusicMode');"
    "  const menuMobileMode = document.getElementById('menuMobileMode');"
    "  const startBtn = document.getElementById('startBtn');"
    "  const restartBtn = document.getElementById('restartBtn');"
    "  const openMenuBtn = document.getElementById('openMenuBtn');"
    "  const finalLenEl = document.getElementById('finalLen');"
    "  const finalKillsEl = document.getElementById('finalKills');"
    "  const finalHiEl = document.getElementById('finalHi');"
    "  const inGameMobile = document.getElementById('inGameMobile');"
    "  const joyZone = document.getElementById('joyZone');"
    "  const joyKnob = document.getElementById('joyKnob');"
    "  const mobileNitroBtn = document.getElementById('mobileNitroBtn');"
    "  menuMobileMode.value = INITIAL_MOBILE_CONTROLS;"
    "  const WORLD_R = 1450;"
    "  const BOT_COUNT = isTouchDevice ? 9 : 14;"
    "  const MIN_SCORE_FOR_NITRO = 4;"
    "  const BASE_SEGS = 18;"
    "  const STORAGE_KEY = 'guerrilha_mufasa_final_v25_hi';"
    "  let highScore = Number(localStorage.getItem(STORAGE_KEY) || 0);"
    "  hiEl.textContent = String(highScore);"
    "  let musicDisabled = false;"
    "  let musicPlaying = false;"
    "  let activeTrackKey = 'need_me';"
    "  let beatTimer = null;"
    "  let audioCtx = null;"
    "  let beatStep = 0;"
    "  let dprScale = 1;"
    "  function getActiveTrack() { return TRACK_META[activeTrackKey] || TRACK_META.need_me; }"
    "  function syncMusicButtonLabel() {"
    "    const lbl = getActiveTrack().label;"
    "    musicToggleBtn.textContent = musicPlaying ? ('🔊 ' + lbl + ': Pausar') : ('🎵 ' + lbl + ': Tocar');"
    "  }"
    "  function ensureAudioContextUnlocked() {"
    "    const AC = window.AudioContext || window.webkitAudioContext;"
    "    if (!AC) return null;"
    "    if (!audioCtx) audioCtx = new AC();"
    "    if (audioCtx.state === 'suspended') { audioCtx.resume().catch(() => {}); }"
    "    return audioCtx;"
    "  }"
    "  function sendYtCommand(func) { if (!ytMusicFrame || !ytMusicFrame.contentWindow) return; ytMusicFrame.contentWindow.postMessage(JSON.stringify({ event: 'command', func: func, args: [] }), '*'); }"
    "  function sendScCommand(method, value) {"
    "    if (!scMusicFrame || !scMusicFrame.contentWindow) return;"
    "    const payload = value !== undefined ? { method, value } : { method };"
    "    scMusicFrame.contentWindow.postMessage(JSON.stringify(payload), '*');"
    "  }"
    "  function stopAllPlayers() {"
    "    stopSynthLoop();"
    "    directAudio.pause();"
    "    sendYtCommand('pauseVideo');"
    "    sendScCommand('pause');"
    "  }"
    "  function playSelectedSource() {"
    "    const track = getActiveTrack();"
    "    ensureAudioContextUnlocked();"
    "    stopSynthLoop();"
    "    if (AUDIO_MP3_URLS[activeTrackKey] || '') {"
    "      directAudio.play().catch(() => {});"
    "    } else {"
    "      startSynthLoop();"
    "    }"
    "    if (track.source === 'soundcloud') {"
    "      sendYtCommand('pauseVideo');"
    "      sendScCommand('setVolume', 100);"
    "      sendScCommand('play');"
    "    } else {"
    "      sendScCommand('pause');"
    "      if (track.ytId) { sendYtCommand('unMute'); sendYtCommand('playVideo'); }"
    "    }"
    "  }"
    "  function applyTrackSource(trackKey, autoplay) {"
    "    activeTrackKey = TRACK_META[trackKey] ? trackKey : 'need_me';"
    "    const meta = getActiveTrack();"
    "    const mp3 = AUDIO_MP3_URLS[activeTrackKey] || '';"
    "    if (mp3) {"
    "      directAudio.src = mp3; directAudio.currentTime = 0;"
    "      if (autoplay) directAudio.play().catch(() => {});"
    "    } else {"
    "      directAudio.pause(); directAudio.removeAttribute('src');"
    "    }"
    "    if (meta.source === 'youtube' && meta.ytId && ytMusicFrame) {"
    "      const targetSrc = 'https://www.youtube.com/embed/' + meta.ytId + '?enablejsapi=1&playsinline=1&loop=1&playlist=' + meta.ytId;"
    "      if (ytMusicFrame.src !== targetSrc) ytMusicFrame.src = targetSrc;"
    "    }"
    "    if (meta.source === 'soundcloud' && meta.scUrl && scMusicFrame) {"
    "      const targetSc = 'https://w.soundcloud.com/player/?url=' + encodeURIComponent(meta.scUrl) + '&auto_play=false&loop=true';"
    "      if (scMusicFrame.src !== targetSc) scMusicFrame.src = targetSc;"
    "    }"
    "    if (autoplay) { playSelectedSource(); }"
    "    syncMusicButtonLabel();"
    "  }"
    "  function startSynthLoop() {"
    "    stopSynthLoop();"
    "    const ctxAudio = ensureAudioContextUnlocked();"
    "    if (!ctxAudio) return;"
    "    beatTimer = setInterval(() => {"
    "      const meta = getActiveTrack();"
    "      const mp3 = AUDIO_MP3_URLS[activeTrackKey] || '';"
    "      if (!musicPlaying || musicDisabled || mp3) return;"
    "      const ctxNow = ensureAudioContextUnlocked();"
    "      if (!ctxNow) return;"
    "      const notes = meta.notes;"
    "      const now = ctxNow.currentTime;"
    "      const osc = ctxNow.createOscillator();"
    "      const gain = ctxNow.createGain();"
    "      osc.type = isTouchDevice ? 'sine' : (meta.wave || 'triangle');"
    "      osc.frequency.setValueAtTime(notes[beatStep % notes.length], now);"
    "      gain.gain.setValueAtTime(0.001, now);"
    "      gain.gain.exponentialRampToValueAtTime(isTouchDevice ? 0.065 : 0.04, now + 0.02);"
    "      gain.gain.exponentialRampToValueAtTime(0.0008, now + 0.22);"
    "      osc.connect(gain); gain.connect(ctxNow.destination);"
    "      osc.start(now); osc.stop(now + 0.24);"
    "      beatStep += 1;"
    "    }, 250);"
    "  }"
    "  function stopSynthLoop() { if (beatTimer) { clearInterval(beatTimer); beatTimer = null; } }"
    "  function applyMusicDisabled(disabled) {"
    "    musicDisabled = disabled;"
    "    if (disabled) menuMusicMode.value = 'disabled';"
    "    musicBar.classList.toggle('disabled-mode', disabled);"
    "    if (disabled) { musicPlaying = false; stopAllPlayers(); syncMusicButtonLabel(); }"
    "  }"
    "  function triggerMatchMusicOnStart() {"
    "    const sel = menuMusicMode.value;"
    "    if (musicDisabled || sel === 'disabled') { musicPlaying = false; syncMusicButtonLabel(); return; }"
    "    activeTrackKey = TRACK_META[sel] ? sel : 'need_me';"
    "    musicPlaying = true;"
    "    applyTrackSource(activeTrackKey, true);"
    "  }"
    "  function toggleMusicManual() {"
    "    if (musicDisabled || menuMusicMode.value === 'disabled') return;"
    "    if (musicPlaying) {"
    "      musicPlaying = false; stopAllPlayers(); syncMusicButtonLabel();"
    "    } else {"
    "      musicPlaying = true; syncMusicButtonLabel(); playSelectedSource();"
    "    }"
    "  }"
    "  menuMusicMode.addEventListener('change', () => {"
    "    const val = menuMusicMode.value;"
    "    if (val === 'disabled') { applyMusicDisabled(true); return; }"
    "    musicDisabled = false;"
    "    musicBar.classList.remove('disabled-mode');"
    "    applyTrackSource(val, musicPlaying);"
    "  });"
    "  musicToggleBtn.addEventListener('click', (e) => { e.stopPropagation(); toggleMusicManual(); focusCanvas(); });"
    "  musicDisableBtn.addEventListener('click', (e) => { e.stopPropagation(); applyMusicDisabled(true); focusCanvas(); });"
    "  syncMusicButtonLabel();"
    "  const PLAYER_PALETTES = {"
    "    neon_green:    { main: '#39ff14', light: '#8aff70', belly: '#e9d5a1', dark: '#169c00', eye: '#171738', cheek: '#ff2a55', tongue: '#ff1e42', glow: '#39ff14' },"
    "    electric_cyan: { main: '#00f5ff', light: '#7cfaff', belly: '#f0e2c2', dark: '#008b99', eye: '#141e30', cheek: '#ff3b6b', tongue: '#ff2456', glow: '#00f5ff' },"
    "    hot_pink:      { main: '#ff2a85', light: '#ff7cb5', belly: '#f8dfc8', dark: '#9e0047', eye: '#1e1035', cheek: '#ffe600', tongue: '#ff0055', glow: '#ff2a85' },"
    "    sun_yellow:    { main: '#ffe600', light: '#fff37a', belly: '#fff7db', dark: '#b38f00', eye: '#1a1a2e', cheek: '#ff2e36', tongue: '#ff1e2d', glow: '#ffe600' },"
    "    neon_purple:   { main: '#b537ff', light: '#d68aff', belly: '#efe0ff', dark: '#6200b3', eye: '#160d29', cheek: '#00f5ff', tongue: '#ff2a85', glow: '#b537ff' },"
    "    bright_orange: { main: '#ff6b00', light: '#ffa35c', belly: '#ffe3c2', dark: '#a83800', eye: '#1d1226', cheek: '#ffe600', tongue: '#ff1a1a', glow: '#ff6b00' },"
    "    electric_blue: { main: '#2979ff', light: '#7ab0ff', belly: '#dceaff', dark: '#0d3fa8', eye: '#0f172a', cheek: '#ff4081', tongue: '#ff1744', glow: '#448aff' },"
    "    laser_magenta: { main: '#ff00aa', light: '#ff70d0', belly: '#ffd6f2', dark: '#990066', eye: '#1a0b2e', cheek: '#00ffcc', tongue: '#ff0066', glow: '#ff00aa' },"
    "    vibrant_lime:  { main: '#aaff00', light: '#ceff66', belly: '#f0ffd1', dark: '#5c9900', eye: '#16202a', cheek: '#ff3d7f', tongue: '#ff1f5a', glow: '#aaff00' },"
    "    neon_coral:    { main: '#ff4d4d', light: '#ff9494', belly: '#ffe0d6', dark: '#a61c1c', eye: '#1c1226', cheek: '#ffe600', tongue: '#ff0033', glow: '#ff4d4d' },"
    "    glow_aqua:     { main: '#00ffaa', light: '#7affd4', belly: '#dcfce7', dark: '#009966', eye: '#0f172a', cheek: '#ff477e', tongue: '#ff1e56', glow: '#00ffaa' },"
    "    radiant_gold:  { main: '#ffbe0b', light: '#ffd966', belly: '#fff3c4', dark: '#a67300', eye: '#1c162b', cheek: '#ff3366', tongue: '#ff1144', glow: '#ffbe0b' }"
    "  };"
    "  const BG_THEMES = {"
    "    abyss:        { bg: '#070d1a', grid: 'rgba(56, 189, 248, 0.11)', ring: '#38bdf8' },"
    "    obsidian:     { bg: '#0b0d10', grid: 'rgba(148, 163, 184, 0.11)', ring: '#f87171' },"
    "    forest:       { bg: '#071610', grid: 'rgba(52, 211, 153, 0.11)', ring: '#34d399' },"
    "    crimson_void: { bg: '#17070c', grid: 'rgba(251, 113, 133, 0.11)', ring: '#fb7185' }"
    "  };"
    "  const BOT_NAMES = ['Viper', 'CobraX', 'Neon', 'Sly', 'Nagini', 'Zara', 'Flash', 'Kobra', 'Mamba', 'Venom', 'Psy', 'Rex', 'Volt', 'Luna'];"
    "  function randomAssortedPalette() {"
    "    const hue = Math.floor(Math.random() * 360);"
    "    const sat = 85 + Math.floor(Math.random() * 15);"
    "    const light = 56 + Math.floor(Math.random() * 14);"
    "    const cheekHue = (hue + 145 + Math.floor(Math.random() * 70)) % 360;"
    "    return {"
    "      main: 'hsl(' + hue + ', ' + sat + '%, ' + light + '%)',"
    "      light: 'hsl(' + hue + ', 100%, ' + Math.min(84, light + 18) + '%)',"
    "      belly: 'hsl(' + ((hue + 32) % 360) + ', 65%, 80%)',"
    "      dark: 'hsl(' + hue + ', ' + sat + '%, ' + Math.max(24, light - 24) + '%)',"
    "      eye: '#1e1b4b',"
    "      cheek: 'hsl(' + cheekHue + ', 95%, 62%)',"
    "      tongue: 'hsl(' + ((hue + 180) % 360) + ', 95%, 58%)',"
    "      glow: 'hsl(' + hue + ', 100%, 66%)'"
    "    };"
    "  }"
    "  let selectedColor = 'neon_green';"
    "  let selectedBg = 'abyss';"
    "  let psyMode = 'psy_neon';"
    "  let mobileControlsEnabled = INITIAL_MOBILE_CONTROLS === 'on';"
    "  let abatePopupTimer = null;"
    "  let player = null, bots = [], foods = [], sparks = [];"
    "  let kills = 0, inMenu = true, gameOver = false, camX = 0, camY = 0, tickCount = 0;"
    "  let viewW = 360, viewH = 560;"
    "  const keys = { left: false, right: false, boost: false };"
    "  let mouseDownBoost = false, mouseActive = false, mouseScreenX = 0, mouseScreenY = 0;"
    "  let joyActive = false, joyAngle = 0, mobileNitroHeld = false;"
    "  function resize() {"
    "    viewW = Math.max(240, gameBox.clientWidth || 360);"
    "    viewH = Math.max(220, gameBox.clientHeight || 560);"
    "    const rawDpr = window.devicePixelRatio || 1;"
    "    dprScale = isTouchDevice ? Math.min(1.5, rawDpr) : Math.min(2, rawDpr);"
    "    canvas.width = Math.floor(viewW * dprScale);"
    "    canvas.height = Math.floor(viewH * dprScale);"
    "  }"
    "  window.addEventListener('resize', resize); resize();"
    "  function focusCanvas() { try { canvas.focus({ preventScroll: true }); } catch (_) { canvas.focus(); } }"
    "  function getCleanNick() { const raw = (menuNick.value || '').trim(); return raw ? raw.slice(0, 16) : 'Mufasa'; }"
    "  function triggerAbatePopup() {"
    "    abatePopupEl.textContent = '+1 abate'; abatePopupEl.classList.add('show');"
    "    if (abatePopupTimer) clearTimeout(abatePopupTimer);"
    "    abatePopupTimer = setTimeout(() => abatePopupEl.classList.remove('show'), 1250);"
    "  }"
    "  document.querySelectorAll('.swatch-btn').forEach((btn) => {"
    "    btn.addEventListener('click', () => {"
    "      document.querySelectorAll('.swatch-btn').forEach((b) => b.classList.remove('active'));"
    "      btn.classList.add('active'); selectedColor = btn.dataset.color; drawPreviewSnake();"
    "    });"
    "  });"
    "  function psyHue(offset) { return ((tickCount * 4 + offset) % 360 + 360) % 360; }"
    "  function psyColor(offset, sat, light) { return 'hsl(' + psyHue(offset) + ', ' + (sat || 95) + '%, ' + (light || 62) + '%)'; }"
    "  function drawPreviewSnake() {"
    "    psyMode = menuPsyMode.value;"
    "    const pal = PLAYER_PALETTES[selectedColor] || PLAYER_PALETTES.neon_green;"
    "    pCtx.clearRect(0, 0, previewCanvas.width, previewCanvas.height);"
    "    const segs = [];"
    "    for (let i = 0; i < 18; i++) { const t = i / 17; segs.push({ x: 132 - i * 5.6, y: 31 + Math.sin(t * Math.PI * 1.4) * 10 }); }"
    "    renderSnakeToContext(pCtx, { name: getCleanNick(), pal, angle: Math.atan2(segs[0].y - segs[1].y, segs[0].x - segs[1].x), segs, radius: 8.5, boost: psyMode !== 'clean' }, false);"
    "  }"
    "  function makeSnake(x, y, angle, initialScore, pal, name, isPlayer) {"
    "    const segs = []; const len = BASE_SEGS + Math.floor(initialScore * 0.85);"
    "    for (let i = 0; i < len; i++) segs.push({ x: x - Math.cos(angle) * i * 5.5, y: y - Math.sin(angle) * i * 5.5 });"
    "    return { name, isPlayer, pal, angle, segs, radius: 11.5, score: initialScore, boost: false, aiTimer: 0, nitroDrainAcc: 0, hueOffset: Math.floor(Math.random() * 360) };"
    "  }"
    "  function spawnFood(x, y, value, color) {"
    "    const maxFoods = isTouchDevice ? 260 : 460;"
    "    if (foods.length > maxFoods) return;"
    "    foods.push({ x, y, value: value || 1, r: value > 1 ? 6.5 : 4.2, color: color || 'hsl(' + Math.floor(Math.random() * 360) + ', 95%, 64%)', phase: Math.random() * Math.PI * 2 });"
    "  }"
    "  function spawnRandomFoods(count) {"
    "    for (let i = 0; i < count; i++) { const a = Math.random() * Math.PI * 2; const d = Math.sqrt(Math.random()) * (WORLD_R - 40); spawnFood(Math.cos(a) * d, Math.sin(a) * d, 1); }"
    "  }"
    "  function spawnBot(index) {"
    "    const a = Math.random() * Math.PI * 2; const d = 240 + Math.random() * (WORLD_R - 340);"
    "    return makeSnake(Math.cos(a) * d, Math.sin(a) * d, Math.random() * Math.PI * 2, 8 + Math.floor(Math.random() * 20), randomAssortedPalette(), BOT_NAMES[index % BOT_NAMES.length], false);"
    "  }"
    "  function startMatch() {"
    "    resize(); selectedBg = menuBgTheme.value; psyMode = menuPsyMode.value;"
    "    mobileControlsEnabled = menuMobileMode.value === 'on' || isTouchDevice;"
    "    menuMobileMode.value = mobileControlsEnabled ? 'on' : 'off';"
    "    inGameMobile.classList.toggle('enabled', mobileControlsEnabled);"
    "    resetJoystick(); mobileNitroHeld = false; abatePopupEl.classList.remove('show');"
    "    const musicEnabledInMenu = menuMusicMode.value !== 'disabled';"
    "    applyMusicDisabled(!musicEnabledInMenu);"
    "    if (musicEnabledInMenu) triggerMatchMusicOnStart();"
    "    const pal = PLAYER_PALETTES[selectedColor] || PLAYER_PALETTES.neon_green;"
    "    player = makeSnake(0, 0, 0, 10, pal, getCleanNick(), true);"
    "    bots = []; for (let i = 0; i < BOT_COUNT; i++) bots.push(spawnBot(i));"
    "    foods = []; sparks = []; spawnRandomFoods(isTouchDevice ? 140 : 240);"
    "    kills = 0; inMenu = false; gameOver = false; camX = 0; camY = 0;"
    "    lenEl.textContent = String(Math.floor(player.score)); killEl.textContent = '0'; nitroEl.textContent = '';"
    "    menuOverlay.classList.remove('show'); overOverlay.classList.remove('show'); focusCanvas();"
    "  }"
    "  function showMenu() {"
    "    inMenu = true; gameOver = false; mobileNitroHeld = false; mouseDownBoost = false; resetJoystick();"
    "    overOverlay.classList.remove('show'); menuOverlay.classList.add('show'); drawPreviewSnake();"
    "  }"
    "  startBtn.addEventListener('click', startMatch);"
    "  restartBtn.addEventListener('click', startMatch);"
    "  openMenuBtn.addEventListener('click', showMenu);"
    "  menuNick.addEventListener('input', drawPreviewSnake);"
    "  function setKey(e, down) {"
    "    if (document.activeElement === menuNick) return;"
    "    const k = (e.key || '').toLowerCase(); const c = e.code || '';"
    "    const left = k === 'arrowleft' || c === 'ArrowLeft' || k === 'a' || c === 'KeyA';"
    "    const right = k === 'arrowright' || c === 'ArrowRight' || k === 'd' || c === 'KeyD';"
    "    const boost = k === 'arrowup' || c === 'ArrowUp' || k === 'w' || c === 'KeyW' || k === ' ' || c === 'Space';"
    "    if (left || right || boost) { e.preventDefault(); e.stopPropagation(); }"
    "    if (left) { keys.left = down; if (down) { mouseActive = false; joyActive = false; } }"
    "    if (right) { keys.right = down; if (down) { mouseActive = false; joyActive = false; } }"
    "    if (boost) keys.boost = down;"
    "    if (down && (k === 'enter' || k === ' ')) { if (inMenu || gameOver) startMatch(); }"
    "  }"
    "  function bindKeys(target) {"
    "    if (!target) return;"
    "    target.addEventListener('keydown', (e) => setKey(e, true), { capture: true, passive: false });"
    "    target.addEventListener('keyup', (e) => setKey(e, false), { capture: true, passive: false });"
    "  }"
    "  bindKeys(window); bindKeys(document); bindKeys(canvas);"
    "  try { if (window.parent && window.parent !== window) bindKeys(window.parent); } catch (err) {}"
    "  canvas.addEventListener('mousedown', (e) => { if (e.button !== 0) return; focusCanvas(); if (!inMenu && !gameOver) mouseDownBoost = true; });"
    "  window.addEventListener('mouseup', () => { mouseDownBoost = false; });"
    "  canvas.addEventListener('mousemove', (e) => { const r = canvas.getBoundingClientRect(); mouseScreenX = e.clientX - r.left; mouseScreenY = e.clientY - r.top; mouseActive = true; });"
    "  function updateJoystick(clientX, clientY) {"
    "    const r = joyZone.getBoundingClientRect(); const cx = r.left + r.width / 2; const cy = r.top + r.height / 2; const maxR = r.width * 0.36;"
    "    const dx = clientX - cx; const dy = clientY - cy; const dist = Math.hypot(dx, dy);"
    "    if (dist > 4) { joyAngle = Math.atan2(dy, dx); joyActive = true; mouseActive = false; keys.left = false; keys.right = false; }"
    "    const clamped = Math.min(dist, maxR);"
    "    const kx = dist > 0.001 ? (dx / dist) * clamped : 0; const ky = dist > 0.001 ? (dy / dist) * clamped : 0;"
    "    joyKnob.style.transform = 'translate(' + kx.toFixed(1) + 'px, ' + ky.toFixed(1) + 'px)';"
    "  }"
    "  function resetJoystick() { joyActive = false; joyKnob.style.transform = 'translate(0px, 0px)'; }"
    "  joyZone.addEventListener('pointerdown', (e) => { e.preventDefault(); e.stopPropagation(); focusCanvas(); joyZone.setPointerCapture(e.pointerId); updateJoystick(e.clientX, e.clientY); });"
    "  joyZone.addEventListener('pointermove', (e) => { if (!joyZone.hasPointerCapture(e.pointerId)) return; e.preventDefault(); e.stopPropagation(); updateJoystick(e.clientX, e.clientY); });"
    "  joyZone.addEventListener('pointerup', (e) => { if (joyZone.hasPointerCapture(e.pointerId)) joyZone.releasePointerCapture(e.pointerId); resetJoystick(); });"
    "  joyZone.addEventListener('pointercancel', resetJoystick);"
    "  mobileNitroBtn.addEventListener('pointerdown', (e) => { e.preventDefault(); e.stopPropagation(); focusCanvas(); mobileNitroBtn.setPointerCapture(e.pointerId); mobileNitroHeld = true; });"
    "  mobileNitroBtn.addEventListener('pointerup', (e) => { if (mobileNitroBtn.hasPointerCapture(e.pointerId)) mobileNitroBtn.releasePointerCapture(e.pointerId); mobileNitroHeld = false; });"
    "  mobileNitroBtn.addEventListener('pointercancel', () => { mobileNitroHeld = false; });"
    "  function dropFoodFromSnake(s) {"
    "    const step = Math.max(3, Math.floor(s.segs.length / (isTouchDevice ? 14 : 26)));"
    "    for (let i = 0; i < s.segs.length; i += step) {"
    "      const seg = s.segs[i];"
    "      spawnFood(seg.x + (Math.random() - 0.5) * 14, seg.y + (Math.random() - 0.5) * 14, 3, psyMode === 'psy_acid' ? psyColor(i * 18, 98, 65) : s.pal.light);"
    "    }"
    "  }"
    "  function normalizeAngle(a) { while (a > Math.PI) a -= Math.PI * 2; while (a < -Math.PI) a += Math.PI * 2; return a; }"
    "  function emitNitroSparks(s) {"
    "    const tail = s.segs[s.segs.length - 1]; const maxSparks = isTouchDevice ? 45 : 120; if (!tail || sparks.length > maxSparks) return;"
    "    const count = isTouchDevice ? 1 : 3;"
    "    for (let i = 0; i < count; i++) {"
    "      const spread = (Math.random() - 0.5) * 1.35; const spd = 1.4 + Math.random() * 2.4; const backAngle = s.angle + Math.PI + spread;"
    "      sparks.push({ x: tail.x + (Math.random() - 0.5) * s.radius, y: tail.y + (Math.random() - 0.5) * s.radius, vx: Math.cos(backAngle) * spd, vy: Math.sin(backAngle) * spd, life: 1, color: psyMode === 'psy_acid' ? psyColor(i * 95 + tickCount * 6, 100, 65) : (i % 2 === 0 ? '#fef08a' : s.pal.light) });"
    "    }"
    "  }"
    "  function updateSnake(s, isBot) {"
    "    if (s.isPlayer) {"
    "      if (keys.left) s.angle -= 0.088; if (keys.right) s.angle += 0.088;"
    "      if (joyActive && !keys.left && !keys.right) { const diff = normalizeAngle(joyAngle - s.angle); s.angle += Math.max(-0.1, Math.min(0.1, diff)); }"
    "      else if (mouseActive && !keys.left && !keys.right) { const desired = Math.atan2(mouseScreenY - viewH / 2, mouseScreenX - viewW / 2); const diff = normalizeAngle(desired - s.angle); s.angle += Math.max(-0.098, Math.min(0.098, diff)); }"
    "      const wantsBoost = keys.boost || mouseDownBoost || (mobileControlsEnabled && mobileNitroHeld);"
    "      s.boost = wantsBoost && s.score > MIN_SCORE_FOR_NITRO;"
    "      if (s.boost) { s.score = Math.max(MIN_SCORE_FOR_NITRO, s.score - 0.14); s.nitroDrainAcc += 0.14; if (s.nitroDrainAcc >= 1.5) { s.nitroDrainAcc = 0; const tail = s.segs[s.segs.length - 1]; if (tail) spawnFood(tail.x, tail.y, 1, s.pal.light); } }"
    "      else { s.nitroDrainAcc = 0; }"
    "    } else if (isBot) {"
    "      s.aiTimer -= 1; const head = s.segs[0];"
    "      if (Math.hypot(head.x, head.y) > WORLD_R - 140) { s.angle += normalizeAngle(Math.atan2(-head.y, -head.x) - s.angle) * 0.08; }"
    "      else if (s.aiTimer <= 0) { s.aiTimer = 25 + Math.floor(Math.random() * 45); let best = null, bestD = 220; for (let i = 0; i < foods.length; i += 4) { const f = foods[i]; const d = Math.hypot(f.x - head.x, f.y - head.y); if (d < bestD) { bestD = d; best = f; } } const target = best ? Math.atan2(best.y - head.y, best.x - head.x) : s.angle + (Math.random() - 0.5) * 1.6; s.angle += Math.max(-0.065, Math.min(0.065, normalizeAngle(target - s.angle))); }"
    "      s.boost = false;"
    "    }"
    "    const speed = s.boost ? 4.75 : 2.75; const head = s.segs[0]; const nx = head.x + Math.cos(s.angle) * speed; const ny = head.y + Math.sin(s.angle) * speed;"
    "    s.segs.unshift({ x: nx, y: ny });"
    "    const maxSegsCap = isTouchDevice ? 110 : 220;"
    "    const desiredSegs = Math.min(maxSegsCap, Math.max(10, Math.floor(BASE_SEGS + s.score * 0.85))); while (s.segs.length > desiredSegs) s.segs.pop();"
    "    s.radius = Math.min(18, 10.5 + Math.min(s.score, 120) * 0.035);"
    "    if (s.boost) emitNitroSparks(s);"
    "    for (let i = foods.length - 1; i >= 0; i--) { const f = foods[i]; const dx = nx - f.x; const dy = ny - f.y; const hitR = s.radius + f.r + 3; if (dx * dx + dy * dy < hitR * hitR) { s.score += f.value; foods.splice(i, 1); } }"
    "  }"
    "  function checkCollisions() {"
    "    const all = [player, ...bots]; const pHead = player.segs[0]; const segStep = isTouchDevice ? 3 : 2;"
    "    if (Math.hypot(pHead.x, pHead.y) > WORLD_R) { endGame(); return; }"
    "    for (const b of bots) { const maxHitDist = player.radius + b.radius - 3; const maxSq = maxHitDist * maxHitDist; for (let i = 2; i < b.segs.length; i += segStep) { const seg = b.segs[i]; const dx = pHead.x - seg.x; const dy = pHead.y - seg.y; if (dx * dx + dy * dy < maxSq) { endGame(); return; } } }"
    "    for (let bi = bots.length - 1; bi >= 0; bi--) {"
    "      const b = bots[bi]; const bh = b.segs[0]; let dead = Math.hypot(bh.x, bh.y) > WORLD_R; let killedByPlayer = false;"
    "      if (!dead) { const maxHitDist = b.radius + player.radius - 3; const maxSq = maxHitDist * maxHitDist; for (let i = 2; i < player.segs.length; i += segStep) { const seg = player.segs[i]; const dx = bh.x - seg.x; const dy = bh.y - seg.y; if (dx * dx + dy * dy < maxSq) { dead = true; killedByPlayer = true; break; } } }"
    "      if (!dead) { for (const other of all) { if (other === b || other === player) continue; const maxHitDist = b.radius + other.radius - 3; const maxSq = maxHitDist * maxHitDist; for (let i = 2; i < other.segs.length; i += 4) { const seg = other.segs[i]; const dx = bh.x - seg.x; const dy = bh.y - seg.y; if (dx * dx + dy * dy < maxSq) { dead = true; break; } } if (dead) break; } }"
    "      if (dead) { dropFoodFromSnake(b); if (killedByPlayer) { kills += 1; player.score += 12; triggerAbatePopup(); } bots.splice(bi, 1); bots.push(spawnBot(Math.floor(Math.random() * 100))); }"
    "    }"
    "  }"
    "  function endGame() {"
    "    gameOver = true; mobileNitroHeld = false; mouseDownBoost = false; abatePopupEl.classList.remove('show'); dropFoodFromSnake(player);"
    "    const finalScore = Math.floor(player.score); if (finalScore > highScore) { highScore = finalScore; localStorage.setItem(STORAGE_KEY, String(highScore)); }"
    "    hiEl.textContent = String(highScore); finalLenEl.textContent = String(finalScore); finalKillsEl.textContent = String(kills); finalHiEl.textContent = String(highScore);"
    "    nitroEl.textContent = ''; overOverlay.classList.add('show');"
    "  }"
    "  function updateSparks() { for (let i = sparks.length - 1; i >= 0; i--) { const sp = sparks[i]; sp.x += sp.vx; sp.y += sp.vy; sp.life -= 0.065; if (sp.life <= 0) sparks.splice(i, 1); } }"
    "  function renderSnakeToContext(targetCtx, s, showNickAboveHead) {"
    "    if (!s || !s.segs.length) return;"
    "    targetCtx.save(); targetCtx.lineCap = 'round'; targetCtx.lineJoin = 'round';"
    "    const isAcid = psyMode === 'psy_acid'; const isNeon = psyMode === 'psy_neon'; const total = s.segs.length;"
    "    const stride = isTouchDevice ? (total > 60 ? 3 : 2) : (total > 140 ? 2 : 1);"
    "    if (!isTouchDevice && (isAcid || isNeon || s.boost) && total > 2) {"
    "      targetCtx.save(); targetCtx.globalAlpha = s.boost ? 0.36 : (isAcid ? 0.25 : 0.18);"
    "      targetCtx.strokeStyle = isAcid ? psyColor((s.hueOffset || 0) + 60, 100, 62) : s.pal.glow;"
    "      targetCtx.lineWidth = s.radius * (s.boost ? 2.9 : 2.5); targetCtx.beginPath(); targetCtx.moveTo(s.segs[0].x, s.segs[0].y);"
    "      for (let i = 2; i < total; i += Math.max(2, stride * 2)) targetCtx.lineTo(s.segs[i].x, s.segs[i].y);"
    "      targetCtx.stroke(); targetCtx.restore();"
    "    }"
    "    for (let i = total - 1; i >= stride; i -= stride) {"
    "      const p1 = s.segs[i]; const p2 = s.segs[Math.max(0, i - stride)];"
    "      const neckFactor = i < 4 ? 0.9 - i * 0.03 : 0.8;"
    "      const taper = i < 4 ? neckFactor : Math.max(0.32, neckFactor * (1 - ((i - 3) / Math.max(1, total - 3)) * 0.58));"
    "      const w = s.radius * 2 * taper;"
    "      let bodyCol = s.boost ? s.pal.light : s.pal.main;"
    "      if (isAcid) bodyCol = psyColor((s.hueOffset || 0) + i * 11, 98, s.boost ? 70 : 60); else if (isNeon && s.boost) bodyCol = psyColor(i * 15, 100, 68);"
    "      targetCtx.strokeStyle = bodyCol; targetCtx.lineWidth = w; targetCtx.beginPath(); targetCtx.moveTo(p1.x, p1.y); targetCtx.lineTo(p2.x, p2.y); targetCtx.stroke();"
    "      if (!isTouchDevice && w > 6) {"
    "        targetCtx.strokeStyle = isAcid ? psyColor((s.hueOffset || 0) + i * 11 + 120, 100, 76) : (s.boost ? '#fef9c3' : s.pal.belly);"
    "        targetCtx.globalAlpha = s.boost ? 0.9 : 0.72; targetCtx.lineWidth = w * 0.34; targetCtx.beginPath(); targetCtx.moveTo(p1.x, p1.y); targetCtx.lineTo(p2.x, p2.y); targetCtx.stroke(); targetCtx.globalAlpha = 1;"
    "      }"
    "    }"
    "    const tail = s.segs[total - 1]; targetCtx.fillStyle = isAcid ? psyColor((s.hueOffset || 0) + total * 11, 98, 60) : s.pal.main; targetCtx.beginPath(); targetCtx.arc(tail.x, tail.y, s.radius * 0.32, 0, Math.PI * 2); targetCtx.fill();"
    "    const h = s.segs[0]; const pulse = (s.boost || isAcid) ? 1 + Math.sin(tickCount * 0.45) * 0.08 : 1; const hr = s.radius * 1.18 * pulse;"
    "    targetCtx.save(); targetCtx.translate(h.x, h.y); targetCtx.rotate(s.angle);"
    "    if (!isTouchDevice && (s.boost || isNeon || isAcid)) { targetCtx.strokeStyle = isAcid ? psyColor(0, 100, 70) : '#fde047'; targetCtx.globalAlpha = s.boost ? 0.75 : 0.42; targetCtx.lineWidth = 3; targetCtx.beginPath(); targetCtx.arc(0, 0, hr * 1.32, 0, Math.PI * 2); targetCtx.stroke(); targetCtx.globalAlpha = 1; }"
    "    const tongueWave = Math.sin(tickCount * 0.16);"
    "    if (tongueWave > -0.25) { const ext = hr * (0.95 + Math.max(0, tongueWave) * 0.45); targetCtx.strokeStyle = isAcid ? psyColor(180, 100, 62) : s.pal.tongue; targetCtx.lineWidth = Math.max(2.2, hr * 0.14); targetCtx.beginPath(); targetCtx.moveTo(hr * 0.85, hr * 0.12); targetCtx.lineTo(hr * 0.85 + ext, hr * 0.22); targetCtx.lineTo(hr * 0.85 + ext + 6, hr * 0.1); targetCtx.moveTo(hr * 0.85 + ext, hr * 0.22); targetCtx.lineTo(hr * 0.85 + ext + 6, hr * 0.36); targetCtx.stroke(); }"
    "    targetCtx.fillStyle = '#ffffff'; for (const side of [-1, 1]) { targetCtx.beginPath(); targetCtx.moveTo(hr * 0.78, side * hr * 0.24); targetCtx.lineTo(hr * 0.94, side * hr * 0.18); targetCtx.lineTo(hr * 0.84, side * hr * 0.32); targetCtx.closePath(); targetCtx.fill(); }"
    "    targetCtx.fillStyle = isAcid ? psyColor(s.hueOffset || 0, 98, 62) : (s.boost ? s.pal.light : s.pal.main); targetCtx.beginPath(); targetCtx.ellipse(hr * 0.1, 0, hr * 1.15, hr * 0.96, 0, 0, Math.PI * 2); targetCtx.fill();"
    "    for (const side of [-1, 1]) { const ex = hr * 0.22; const ey = side * hr * 0.42; targetCtx.fillStyle = isAcid ? psyColor(90, 100, 62) : s.pal.cheek; targetCtx.beginPath(); targetCtx.arc(ex - hr * 0.08, ey + side * hr * 0.22, hr * 0.24, 0, Math.PI * 2); targetCtx.fill(); targetCtx.fillStyle = s.pal.eye; targetCtx.beginPath(); targetCtx.arc(ex + hr * 0.14, ey, hr * 0.24, 0, Math.PI * 2); targetCtx.fill(); }"
    "    targetCtx.restore();"
    "    if (showNickAboveHead && s.name) { targetCtx.save(); targetCtx.font = '800 11px Segoe UI, Roboto, Arial, sans-serif'; targetCtx.textAlign = 'center'; targetCtx.textBaseline = 'bottom'; const labelY = h.y - hr - 8; targetCtx.fillStyle = s.isPlayer ? '#ffffff' : '#e2e8f0'; targetCtx.fillText(s.name, h.x, labelY); targetCtx.restore(); }"
    "    targetCtx.restore();"
    "  }"
    "  function drawSnake(s) { renderSnakeToContext(ctx, s, true); }"
    "  function drawWorld() {"
    "    const theme = BG_THEMES[selectedBg] || BG_THEMES.abyss; const isAcid = psyMode === 'psy_acid'; const isNeon = psyMode === 'psy_neon';"
    "    ctx.save(); ctx.scale(dprScale, dprScale);"
    "    ctx.fillStyle = theme.bg; ctx.fillRect(0, 0, viewW, viewH);"
    "    if (!isTouchDevice && (isAcid || isNeon)) { const pulseAlpha = 0.08 + Math.sin(tickCount * 0.06) * 0.04; ctx.fillStyle = isAcid ? 'hsla(' + psyHue(0) + ', 100%, 55%, ' + pulseAlpha + ')' : 'hsla(' + psyHue(200) + ', 90%, 55%, ' + (pulseAlpha * 0.7) + ')'; ctx.fillRect(0, 0, viewW, viewH); }"
    "    ctx.save(); ctx.translate(viewW / 2 - camX, viewH / 2 - camY);"
    "    const step = isTouchDevice ? 80 : 60; const startX = Math.floor((camX - viewW / 2) / step) * step; const startY = Math.floor((camY - viewH / 2) / step) * step;"
    "    ctx.strokeStyle = isAcid ? 'hsla(' + psyHue(40) + ', 95%, 60%, 0.16)' : theme.grid; ctx.lineWidth = 1;"
    "    for (let x = startX; x < camX + viewW / 2 + step; x += step) { ctx.beginPath(); ctx.moveTo(x, camY - viewH / 2); ctx.lineTo(x, camY + viewH / 2); ctx.stroke(); }"
    "    for (let y = startY; y < camY + viewH / 2 + step; y += step) { ctx.beginPath(); ctx.moveTo(camX - viewW / 2, y); ctx.lineTo(camX + viewW / 2, y); ctx.stroke(); }"
    "    ctx.strokeStyle = isAcid ? psyColor(0, 100, 62) : theme.ring; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, WORLD_R, 0, Math.PI * 2); ctx.stroke();"
    "    const pad = 40; const minX = camX - viewW / 2 - pad; const maxX = camX + viewW / 2 + pad; const minY = camY - viewH / 2 - pad; const maxY = camY + viewH / 2 + pad;"
    "    for (const f of foods) {"
    "      if (f.x < minX || f.x > maxX || f.y < minY || f.y > maxY) continue;"
    "      const col = isAcid ? psyColor((f.phase || 0) * 60, 100, 65) : f.color;"
    "      if (!isTouchDevice) { const glowR = f.r * (1.75 + Math.sin(tickCount * 0.12 + (f.phase || 0)) * 0.35); ctx.globalAlpha = 0.25; ctx.fillStyle = col; ctx.beginPath(); ctx.arc(f.x, f.y, glowR, 0, Math.PI * 2); ctx.fill(); ctx.globalAlpha = 1; }"
    "      ctx.fillStyle = col; ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2); ctx.fill();"
    "    }"
    "    for (const sp of sparks) { ctx.globalAlpha = Math.max(0, sp.life); ctx.fillStyle = sp.color; ctx.beginPath(); ctx.arc(sp.x, sp.y, 4.5 * sp.life + 1, 0, Math.PI * 2); ctx.fill(); }"
    "    ctx.globalAlpha = 1;"
    "    for (const b of bots) drawSnake(b);"
    "    if (player && !gameOver) drawSnake(player);"
    "    ctx.restore(); ctx.restore();"
    "  }"
    "  function updateHud() {"
    "    const sc = Math.floor(player.score); lenEl.textContent = String(sc); killEl.textContent = String(kills);"
    "    nitroEl.innerHTML = player.boost ? '<span class=\"nitro-tag\">⚡ NITRO ATIVO</span>' : '';"
    "    if (sc > highScore) { highScore = sc; localStorage.setItem(STORAGE_KEY, String(highScore)); hiEl.textContent = String(highScore); }"
    "    const list = [player, ...bots].slice().sort((a, b) => b.score - a.score).slice(0, 5);"
    "    boardEl.innerHTML = '<div><b>Ranking</b></div>' + list.map((s, i) => '<div>' + (i + 1) + '. ' + s.name + ': ' + Math.floor(s.score) + '</div>').join('');"
    "  }"
    "  function loop() {"
    "    tickCount += 1;"
    "    if (!inMenu && !gameOver && player) {"
    "      updateSnake(player, false); for (const b of bots) updateSnake(b, true); checkCollisions(); updateSparks();"
    "      const minFoods = isTouchDevice ? 120 : 220; if (foods.length < minFoods) spawnRandomFoods(isTouchDevice ? 16 : 24);"
    "      camX += (player.segs[0].x - camX) * 0.14; camY += (player.segs[0].y - camY) * 0.14;"
    "      if (!isTouchDevice || tickCount % 3 === 0) updateHud();"
    "    } else if (inMenu) { selectedBg = menuBgTheme.value; psyMode = menuPsyMode.value; if (tickCount % 4 === 0) drawPreviewSnake(); }"
    "    drawWorld(); requestAnimationFrame(loop);"
    "  }"
    "  drawPreviewSnake(); requestAnimationFrame(loop);"
    "})();"
).replace("__INITIAL_MOBILE_CONTROLS__", default_mobile_controls)

JS_B64 = base64.b64encode(RAW_JS.encode("utf-8")).decode("ascii")
SCRIPT_BLOCK = (
    "<script>(function(){var s=Uint8Array.from(atob('"
    + JS_B64
    + "'),function(c){return c.charCodeAt(0);});"
    + "(new Function(new TextDecoder().decode(s)))();})();</script></body>"
)

FULL_HTML = (
    "<!DOCTYPE html><html lang='pt-BR'><head><meta charset='UTF-8'/>"
    "<meta name='viewport' content='width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover'/>"
    + STYLE_BLOCK
    + BODY_BLOCK
    + SCRIPT_BLOCK
    + "</html>"
)

components.html(FULL_HTML, height=iframe_h, scrolling=False)
