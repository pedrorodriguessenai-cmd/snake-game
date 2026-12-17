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

  .btn-restart
