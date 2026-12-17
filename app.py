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
    default_screen_mode = "mobile_portrait"
elif tela_selecionada == "Celular (Horizontal)":
    box_max_w = "100%"
    box_h = 310
    iframe_h = 330
    default_mobile_controls = "on"
    default_screen_mode = "mobile_landscape"
else:
    box_max_w = "960px"
    box_h = 600
    iframe_h = 635
    default_mobile_controls = "off"
    default_screen_mode = "pc"

STYLE_BLOCK = dedent(
    f"""
    <style>
      * {{
        box-sizing: border-box;
        user-select: none;
        -webkit-user-select: none;
      }}
      input, textarea {{
        user-select: text;
        -webkit-user-select: text;
      }}
      html, body {{
        margin: 0;
        padding: 0;
        width: 100%;
        height: 100%;
        background: transparent;
        font-family: 'Segoe UI', Roboto, -apple-system, Arial, sans-serif;
        overflow: hidden;
      }}
      body {{
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: flex-start;
      }}
      .game-box {{
        position: relative;
        width: 100%;
        max-width: {box_max_w};
        height: {box_h}px;
        border-radius: 12px;
        overflow: hidden;
        background: #0b1120;
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.5);
        border: 2px solid #1e293b;
      }}
      canvas {{
        width: 100%;
        height: 100%;
        display: block;
        cursor: crosshair;
        outline: none;
        touch-action: none;
      }}
      .hud {{
        position: absolute;
        top: 8px;
        left: 8px;
        color: #f8fafc;
        font-size: 11.5px;
        font-weight: 700;
        background: rgba(15, 23, 42, 0.74);
        backdrop-filter: blur(4px);
        padding: 6px 9px;
        border-radius: 9px;
        pointer-events: none;
        line-height: 1.4;
        border: 1px solid rgba(148, 163, 184, 0.2);
        z-index: 5;
      }}
      .nitro-tag {{
        color: #fde047;
        text-shadow: 0 0 10px rgba(250, 204, 21, 0.95);
      }}
      .leaderboard {{
        position: absolute;
        top: 8px;
        right: 8px;
        color: #e2e8f0;
        font-size: 10.5px;
        background: rgba(15, 23, 42, 0.74);
        backdrop-filter: blur(4px);
        padding: 6px 9px;
        border-radius: 9px;
        min-width: 108px;
        pointer-events: none;
        line-height: 1.35;
        border: 1px solid rgba(148, 163, 184, 0.2);
        z-index: 5;
      }}
      .leaderboard b {{
        color: #38bdf8;
      }}
      .music-bar {{
        position: absolute;
        top: 8px;
        left: 50%;
        transform: translateX(-50%);
        display: flex;
        align-items: center;
        gap: 5px;
        background: rgba(15, 23, 42, 0.88);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(148, 163, 184, 0.32);
        border-radius: 999px;
        padding: 3px 9px;
        z-index: 16;
        max-width: calc(100% - 16px);
      }}
      .music-bar.disabled-mode {{
        display: none;
      }}
      .music-btn {{
        background: transparent;
        border: none;
        color: #f8fafc;
        font-size: 10.5px;
        font-weight: 700;
        cursor: pointer;
        padding: 2px 3px;
        white-space: nowrap;
      }}
      .music-disable-btn {{
        background: rgba(248, 113, 113, 0.2);
        border: 1px solid rgba(248, 113, 113, 0.5);
        color: #fca5a5;
        font-size: 9.5px;
        font-weight: 700;
        border-radius: 999px;
        cursor: pointer;
        padding: 2px 6px;
        white-space: nowrap;
      }}
      .yt-mini {{
        width: 1px;
        height: 1px;
        opacity: 0.01;
        pointer-events: none;
        position: absolute;
        border: none;
      }}
      .kill-popup {{
        position: absolute;
        top: 52px;
        left: 50%;
        transform: translateX(-50%) translateY(6px);
        background: rgba(22, 163, 74, 0.92);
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
      }}
      .kill-popup.show {{
        opacity: 1;
        transform: translateX(-50%) translateY(0px);
      }}
      .overlay {{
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
        padding: 8px;
        z-index: 20;
      }}
      .overlay.show {{
        opacity: 1;
        pointer-events: all;
      }}
      .modal {{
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
      }}
      .title-3d {{
        margin: 0 0 5px;
        font-size: 18px;
        font-weight: 900;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        color: #f8fafc;
        text-shadow:
          0 1px 0 #cbd5e1,
          0 2px 0 #94a3b8,
          0 3px 0 #64748b,
          0 4px 0 #475569,
          0 8px 14px rgba(0, 0, 0, 0.75);
      }}
      .menu-sub {{
        margin: 0 0 6px;
        font-size: 11px;
        color: #94a3b8;
      }}
      .preview-box {{
        display: flex;
        align-items: center;
        justify-content: center;
        background: rgba(2, 6, 23, 0.65);
        border: 1px solid #1e293b;
        border-radius: 10px;
        padding: 3px;
        margin-bottom: 6px;
      }}
      #snakePreviewCanvas {{
        width: 170px;
        height: 58px;
        display: block;
        cursor: default;
      }}
      .menu-group {{
        text-align: left;
        margin-bottom: 6px;
      }}
      .menu-group label {{
        display: block;
        font-size: 11px;
        font-weight: 700;
        color: #cbd5e1;
        margin-bottom: 2px;
      }}
      .menu-group input[type="text"] {{
        width: 100%;
        padding: 6px 10px;
        border-radius: 9px;
        border: 1px solid #475569;
        background: #1e293b;
        color: #f8fafc;
        font-size: 14px;
        font-weight: 600;
        outline: none;
      }}
      .menu-group input[type="text"]:focus {{
        border-color: #38bdf8;
      }}
      .color-swatches {{
        display: grid;
        grid-template-columns: repeat(6, 1fr);
        gap: 5px;
      }}
      .swatch-btn {{
        height: 26px;
        border-radius: 8px;
        border: 2px solid rgba(255, 255, 255, 0.22);
        cursor: pointer;
        padding: 0;
      }}
      .swatch-btn.active {{
        border-color: #ffffff;
        box-shadow: 0 0 0 2px #38bdf8, 0 0 12px rgba(56, 189, 248, 0.75);
      }}
      .menu-group select {{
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
      }}
      .btn-primary {{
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
      }}
      .btn-secondary {{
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
      }}
      .over-title {{
        color: #f87171 !important;
        font-size: 18px !important;
      }}
      .modal p {{
        margin: 5px 0;
        font-size: 14px;
      }}

      /* Joystick à DIREITA e Nitro à ESQUERDA */
      .in-game-mobile {{
        display: none;
        position: absolute;
        inset: 0;
        pointer-events: none;
        z-index: 10;
      }}
      .in-game-mobile.enabled {{
        display: block;
      }}
      .mobile-nitro-btn {{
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
      }}
      .mobile-nitro-btn:active {{
        transform: scale(0.94);
      }}
      .joy-zone {{
        position: absolute;
        right: 12px;
        bottom: 12px;
        width: 96px;
        height: 96px;
        border-radius: 50%;
        background: rgba(15, 23, 42, 0.58);
        border: 2px solid rgba(226, 232, 240, 0.35);
        box-shadow: inset 0 0 16px rgba(0, 0, 0, 0.5);
        touch-action: none;
        pointer-events: all;
      }}
      .joy-knob {{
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
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.45);
        pointer-events: none;
        transform: translate(0px, 0px);
      }}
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
          <button type="button" class="music-btn" id="musicToggleBtn">🎵 Need Me: Tocar</button>
          <button type="button" class="music-disable-btn" id="musicDisableBtn" title="Desabilitar música">✕ Off</button>
        </div>

        <audio id="directAudio" loop preload="auto" playsinline></audio>

        <iframe
          id="ytMusicFrame"
          class="yt-mini"
          src="https://www.youtube.com/embed/QlFyRBqtLmQ?enablejsapi=1&playsinline=1&loop=1&playlist=QlFyRBqtLmQ"
          allow="autoplay; encrypted-media"
          playsinline
          referrerpolicy="strict-origin-when-cross-origin"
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
              <label for="menuMusicMode">🎵 Música (Need Me — xaviersobased)</label>
              <select id="menuMusicMode">
                <option value="enabled">Habilitada (Toca ao entrar na partida)</option>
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

SCRIPT_BLOCK = dedent(
    f"""
    <script>
    (() => {{
      const INITIAL_MOBILE_CONTROLS = "{default_mobile_controls}";
      // Se quiser áudio direto sem miniplayer no iPhone, coloque aqui a URL de um .mp3
      const AUDIO_MP3_URL = "";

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
      const musicToggleBtn = document.getElementById("musicToggleBtn");
      const musicDisableBtn = document.getElementById("musicDisableBtn");
      const directAudio = document.getElementById("directAudio");
      const ytMusicFrame = document.getElementById("ytMusicFrame");

      const menuOverlay = document.getElementById("menuOverlay");
      const overOverlay = document.getElementById("overOverlay");
      const menuNick = document.getElementById("menuNick");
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

      menuMobileMode.value = INITIAL_MOBILE_CONTROLS;

      const WORLD_R = 1450;
      const BOT_COUNT = 14;
      const MIN_SCORE_FOR_NITRO = 4;
      const BASE_SEGS = 18;
      const STORAGE_KEY = "guerrilha_mufasa_final_v17_hi";
      let highScore = Number(localStorage.getItem(STORAGE_KEY) || 0);
      hiEl.textContent = String(highScore);

      let musicDisabled = false;
      let musicPlaying = false;
      let matchMusicRetryTimer = null;
      const YT_URL = "https://www.youtube.com/embed/QlFyRBqtLmQ?enablejsapi=1&playsinline=1&loop=1&playlist=QlFyRBqtLmQ";

      if (AUDIO_MP3_URL) {{
        directAudio.src = AUDIO_MP3_URL;
      }}

      function sendYtCommand(func) {{
        if (!ytMusicFrame || !ytMusicFrame.contentWindow) return;
        ytMusicFrame.contentWindow.postMessage(
          JSON.stringify({{ event: "command", func, args: [] }}),
          "*"
        );
      }}

      function applyMusicDisabled(disabled) {{
        musicDisabled = disabled;
        menuMusicMode.value = disabled ? "disabled" : "enabled";
        musicBar.classList.toggle("disabled-mode", disabled);
        if (disabled) {{
          musicPlaying = false;
          if (matchMusicRetryTimer) clearTimeout(matchMusicRetryTimer);
          directAudio.pause();
          sendYtCommand("pauseVideo");
          ytMusicFrame.src = "about:blank";
          musicToggleBtn.textContent = "🎵 Need Me: Tocar";
        }} else if (!AUDIO_MP3_URL && (!ytMusicFrame.src || ytMusicFrame.src === "about:blank")) {{
          ytMusicFrame.src = YT_URL;
        }}
      }}

      function setMusicState(play) {{
        if (musicDisabled || menuMusicMode.value === "disabled") return;
        musicPlaying = play;
        if (play) {{
          if (!AUDIO_MP3_URL && (!ytMusicFrame.src || ytMusicFrame.src === "about:blank")) {{
            ytMusicFrame.src = YT_URL;
          }}
          if (AUDIO_MP3_URL) {{
            directAudio.play().catch(() => {{}});
          }}
          sendYtCommand("playVideo");
          if (matchMusicRetryTimer) clearTimeout(matchMusicRetryTimer);
          matchMusicRetryTimer = setTimeout(() => {{
            if (musicPlaying && !musicDisabled) {{
              sendYtCommand("playVideo");
            }}
          }}, 450);
        }} else {{
          if (matchMusicRetryTimer) clearTimeout(matchMusicRetryTimer);
          directAudio.pause();
          sendYtCommand("pauseVideo");
        }}
        musicToggleBtn.textContent = play ? "🔊 Need Me: Pausar" : "🎵 Need Me: Tocar";
      }}

      menuMusicMode.addEventListener("change", () => {{
        const isDisabled = menuMusicMode.value === "disabled";
        applyMusicDisabled(isDisabled);
        if (isDisabled) {{
          setMusicState(false);
        }}
      }});

      musicToggleBtn.addEventListener("click", (e) => {{
        e.stopPropagation();
        setMusicState(!musicPlaying);
        focusCanvas();
      }});

      musicDisableBtn.addEventListener("click", (e) => {{
        e.stopPropagation();
        applyMusicDisabled(true);
        focusCanvas();
      }});

      const PLAYER_PALETTES = {{
        neon_green:    {{ main: "#39ff14", light: "#8aff70", belly: "#e9d5a1", dark: "#169c00", eye: "#171738", cheek: "#ff2a55", tongue: "#ff1e42", glow: "#39ff14" }},
        electric_cyan: {{ main: "#00f5ff", light: "#7cfaff", belly: "#f0e2c2", dark: "#008b99", eye: "#141e30", cheek: "#ff3b6b", tongue: "#ff2456", glow: "#00f5ff" }},
        hot_pink:      {{ main: "#ff2a85", light: "#ff7cb5", belly: "#f8dfc8", dark: "#9e0047", eye: "#1e1035", cheek: "#ffe600", tongue: "#ff0055", glow: "#ff2a85" }},
        sun_yellow:    {{ main: "#ffe600", light: "#fff37a", belly: "#fff7db", dark: "#b38f00", eye: "#1a1a2e", cheek: "#ff2e36", tongue: "#ff1e2d", glow: "#ffe600" }},
        neon_purple:   {{ main: "#b537ff", light: "#d68aff", belly: "#efe0ff", dark: "#6200b3", eye: "#160d29", cheek: "#00f5ff", tongue: "#ff2a85", glow: "#b537ff" }},
        bright_orange: {{ main: "#ff6b00", light: "#ffa35c", belly: "#ffe3c2", dark: "#a83800", eye: "#1d1226", cheek: "#ffe600", tongue: "#ff1a1a", glow: "#ff6b00" }},
        electric_blue: {{ main: "#2979ff", light: "#7ab0ff", belly: "#dceaff", dark: "#0d3fa8", eye: "#0f172a", cheek: "#ff4081", tongue: "#ff1744", glow: "#448aff" }},
        laser_magenta: {{ main: "#ff00aa", light: "#ff70d0", belly: "#ffd6f2", dark: "#990066", eye: "#1a0b2e", cheek: "#00ffcc", tongue: "#ff0066", glow: "#ff00aa" }},
        vibrant_lime:  {{ main: "#aaff00", light: "#ceff66", belly: "#f0ffd1", dark: "#5c9900", eye: "#16202a", cheek: "#ff3d7f", tongue: "#ff1f5a", glow: "#aaff00" }},
        neon_coral:    {{ main: "#ff4
