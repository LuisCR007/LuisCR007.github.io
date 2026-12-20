/**
 * Block Merge — prototipo jugable (puzzle de bloques).
 *
 * Mecánica: tablero de 8x8. El jugador arrastra una de las 3 piezas de la
 * bandeja hacia el tablero con un único gesto (drag & drop / touch). Si la
 * pieza encaja (celdas dentro del tablero y libres), se coloca. Cualquier
 * fila o columna que quede completamente llena se despeja y suma puntos.
 * Cuando ninguna de las 3 piezas de la bandeja cabe en el tablero, termina
 * la partida.
 *
 * Sin dependencias propias: usa Phaser 3 (cargado por CDN en index.html).
 * Sin llamadas de red propias del juego — solo Phaser vía CDN.
 *
 * La lógica pura de tablero (colocar piezas, detectar líneas completas,
 * puntaje) vive en `js/board-logic.js`, sin Phaser ni DOM, para poder
 * probarla con Node (ver `tests/board-logic.test.js`).
 */

(function () {
  'use strict';

  // ---- Configuración del tablero -----------------------------------------
  const GRID = 8;
  const CELL = 36;
  const BOARD_SIZE = GRID * CELL; // 288
  const GAME_WIDTH = 340;
  const GAME_HEIGHT = 620;
  const BOARD_X = (GAME_WIDTH - BOARD_SIZE) / 2;
  const BOARD_Y = 20;
  const TRAY_Y = BOARD_Y + BOARD_SIZE + 70;
  const LIFT_OFFSET = 46; // eleva la pieza sobre el dedo/cursor mientras se arrastra
  const BEST_SCORE_KEY = 'blockmerge_best_score';

  // ---- Catálogo de piezas (polyominós) ------------------------------------
  // Cada celda es [col, row] relativo al origen (0,0) de la pieza.
  const SHAPES = [
    { cells: [[0, 0]], color: 0xff6b6b },
    { cells: [[0, 0], [1, 0]], color: 0x4ecdc4 },
    { cells: [[0, 0], [0, 1]], color: 0x4ecdc4 },
    { cells: [[0, 0], [1, 0], [2, 0]], color: 0xffe66d },
    { cells: [[0, 0], [0, 1], [0, 2]], color: 0xffe66d },
    { cells: [[0, 0], [1, 0], [2, 0], [3, 0]], color: 0x1a936f },
    { cells: [[0, 0], [0, 1], [0, 2], [0, 3]], color: 0x1a936f },
    { cells: [[0, 0], [1, 0], [0, 1], [1, 1]], color: 0xc44536 },
    { cells: [[0, 0], [0, 1], [0, 2], [1, 2]], color: 0x6a4c93 },
    { cells: [[1, 0], [1, 1], [1, 2], [0, 2]], color: 0x6a4c93 },
    { cells: [[0, 0], [1, 0], [2, 0], [0, 1]], color: 0x1982c4 },
    { cells: [[0, 0], [1, 0], [2, 0], [2, 1]], color: 0x1982c4 },
    { cells: [[0, 0], [1, 0], [1, 1], [2, 1]], color: 0x8ac926 },
    { cells: [[1, 0], [2, 0], [0, 1], [1, 1]], color: 0xff595e },
    { cells: [[0, 0], [1, 0], [2, 0], [1, 1]], color: 0xffca3a },
    { cells: [[0, 0], [0, 1], [0, 2], [1, 1]], color: 0xffca3a }
  ];

  function randomShape() {
    return SHAPES[Math.floor(Math.random() * SHAPES.length)];
  }

  function shapeBounds(cells) {
    const maxX = Math.max(...cells.map((c) => c[0]));
    const maxY = Math.max(...cells.map((c) => c[1]));
    return { w: maxX + 1, h: maxY + 1 };
  }

  class BoardScene extends Phaser.Scene {
    constructor() {
      super('board');
    }

    create() {
      this.board = Array.from({ length: GRID }, () => Array(GRID).fill(null));
      this.boardSprites = Array.from({ length: GRID }, () => Array(GRID).fill(null));
      this.bgCells = Array.from({ length: GRID }, () => Array(GRID).fill(null));
      this.trayPieces = [];
      this.score = 0;
      this.best = Number(localStorage.getItem(BEST_SCORE_KEY) || 0);
      this.gameOver = false;

      this.drawBoardBackground();
      this.bindDom();
      this.updateScoreUi();
      this.fillTray();
    }

    drawBoardBackground() {
      // Panel de fondo del tablero.
      this.add
        .rectangle(
          BOARD_X - 6,
          BOARD_Y - 6,
          BOARD_SIZE + 12,
          BOARD_SIZE + 12,
          0x14172c
        )
        .setOrigin(0, 0)
        .setStrokeStyle(2, 0x3a3f6e);

      for (let row = 0; row < GRID; row++) {
        for (let col = 0; col < GRID; col++) {
          const x = BOARD_X + col * CELL + CELL / 2;
          const y = BOARD_Y + row * CELL + CELL / 2;
          const cell = this.add
            .rectangle(x, y, CELL - 3, CELL - 3, 0x232852)
            .setStrokeStyle(1, 0x353b6e);
          this.bgCells[row][col] = cell;
        }
      }
    }

    bindDom() {
      this.scoreEl = document.getElementById('score');
      this.bestEl = document.getElementById('best');
      this.overlayEl = document.getElementById('game-over-overlay');
      this.finalScoreEl = document.getElementById('final-score');

      const restartBtn = document.getElementById('restart-btn');
      const retryBtn = document.getElementById('retry-btn');
      if (restartBtn) restartBtn.addEventListener('click', () => this.resetGame());
      if (retryBtn) retryBtn.addEventListener('click', () => this.resetGame());
    }

    updateScoreUi() {
      if (this.scoreEl) this.scoreEl.textContent = String(this.score);
      if (this.bestEl) this.bestEl.textContent = String(this.best);
    }

    // ---- Bandeja de piezas -------------------------------------------------
    trayFor(slotIndex) {
      const slotCenters = [GAME_WIDTH * (1 / 6), GAME_WIDTH * 0.5, GAME_WIDTH * (5 / 6)];
      return { x: slotCenters[slotIndex], y: TRAY_Y };
    }

    fillTray() {
      for (let i = 0; i < 3; i++) {
        this.spawnTrayPiece(i);
      }
      this.time.delayedCall(50, () => this.checkGameOver());
    }

    spawnTrayPiece(slotIndex) {
      const shapeDef = randomShape();
      const { w, h } = shapeBounds(shapeDef.cells);
      const boundW = w * CELL;
      const boundH = h * CELL;

      const container = this.add.container(0, 0);
      shapeDef.cells.forEach(([cx, cy]) => {
        const rx = cx * CELL - boundW / 2 + CELL / 2;
        const ry = cy * CELL - boundH / 2 + CELL / 2;
        const rect = this.add
          .rectangle(rx, ry, CELL - 4, CELL - 4, shapeDef.color)
          .setStrokeStyle(2, 0xffffff, 0.35);
        container.add(rect);
      });

      const slot = this.trayFor(slotIndex);
      container.setPosition(slot.x, slot.y);
      container.setScale(0);
      container.setSize(boundW, boundH);
      container.setInteractive(
        new Phaser.Geom.Rectangle(-boundW / 2, -boundH / 2, boundW, boundH),
        Phaser.Geom.Rectangle.Contains
      );
      this.input.setDraggable(container);

      const pieceState = {
        container,
        shape: shapeDef,
        boundW,
        boundH,
        slotIndex,
        homeX: slot.x,
        homeY: slot.y
      };
      container.pieceState = pieceState;
      this.trayPieces.push(pieceState);

      this.tweens.add({ targets: container, scale: 1, duration: 180, ease: 'Back.Out' });

      container.on('dragstart', () => {
        if (this.gameOver) return;
        this.children.bringToTop(container);
        this.tweens.add({ targets: container, scale: 1.08, duration: 100 });
      });

      container.on('drag', (pointer, dragX, dragY) => {
        if (this.gameOver) return;
        container.x = dragX;
        container.y = dragY - LIFT_OFFSET;
        this.previewPlacement(pieceState);
      });

      container.on('dragend', () => {
        if (this.gameOver) return;
        this.resolveDrop(pieceState);
      });

      return pieceState;
    }

    // ---- Colocación ---------------------------------------------------------
    anchorForPiece(pieceState) {
      const { container, boundW, boundH } = pieceState;
      const topLeftX = container.x - boundW / 2;
      const topLeftY = container.y - boundH / 2;
      const col = Math.round((topLeftX - BOARD_X) / CELL);
      const row = Math.round((topLeftY - BOARD_Y) / CELL);
      return { row, col };
    }

    canPlaceAt(cells, anchorRow, anchorCol, board) {
      return BoardLogic.canPlaceAt(cells, anchorRow, anchorCol, board, GRID);
    }

    canPieceFitAnywhere(cells) {
      return BoardLogic.canPieceFitAnywhere(cells, this.board, GRID);
    }

    clearPreview() {
      for (let r = 0; r < GRID; r++) {
        for (let c = 0; c < GRID; c++) {
          if (this.board[r][c] === null) {
            this.bgCells[r][c].setFillStyle(0x232852);
          }
        }
      }
    }

    previewPlacement(pieceState) {
      this.clearPreview();
      const { row, col } = this.anchorForPiece(pieceState);
      const valid = this.canPlaceAt(pieceState.shape.cells, row, col, this.board);
      pieceState.shape.cells.forEach(([cx, cy]) => {
        const r = row + cy;
        const c = col + cx;
        if (r >= 0 && r < GRID && c >= 0 && c < GRID && this.board[r][c] === null) {
          this.bgCells[r][c].setFillStyle(valid ? 0x3fae5c : 0x9e3d4a);
        }
      });
    }

    resolveDrop(pieceState) {
      const { container, shape } = pieceState;
      const { row, col } = this.anchorForPiece(pieceState);
      this.clearPreview();

      if (this.canPlaceAt(shape.cells, row, col, this.board)) {
        this.placePiece(pieceState, row, col);
      } else {
        this.tweens.add({
          targets: container,
          x: pieceState.homeX,
          y: pieceState.homeY,
          scale: 1,
          duration: 160,
          ease: 'Sine.easeOut'
        });
      }
    }

    placePiece(pieceState, anchorRow, anchorCol) {
      const { container, shape } = pieceState;

      shape.cells.forEach(([cx, cy]) => {
        const r = anchorRow + cy;
        const c = anchorCol + cx;
        this.board[r][c] = shape.color;
        const x = BOARD_X + c * CELL + CELL / 2;
        const y = BOARD_Y + r * CELL + CELL / 2;
        const rect = this.add
          .rectangle(x, y, CELL - 3, CELL - 3, shape.color)
          .setStrokeStyle(2, 0xffffff, 0.35)
          .setScale(0.6)
          .setAlpha(0.7);
        this.tweens.add({ targets: rect, scale: 1, alpha: 1, duration: 120 });
        this.boardSprites[r][c] = rect;
      });

      this.score += shape.cells.length;
      container.destroy();
      this.trayPieces = this.trayPieces.filter((p) => p !== pieceState);

      this.clearFullLines();
      this.updateScoreUi();

      if (this.trayPieces.length === 0) {
        this.fillTray();
      } else {
        this.checkGameOver();
      }
    }

    clearFullLines() {
      const { fullRows, fullCols } = BoardLogic.findFullLines(this.board, GRID);

      const linesCleared = fullRows.length + fullCols.length;
      if (linesCleared === 0) return;

      const cellsToClear = BoardLogic.cellsToClearFor(fullRows, fullCols, GRID);

      cellsToClear.forEach((key) => {
        const [r, c] = key.split(',').map(Number);
        const sprite = this.boardSprites[r][c];
        if (sprite) {
          this.tweens.add({
            targets: sprite,
            scale: 0,
            alpha: 0,
            duration: 180,
            ease: 'Back.In',
            onComplete: () => sprite.destroy()
          });
        }
        this.board[r][c] = null;
        this.boardSprites[r][c] = null;
      });

      this.score += BoardLogic.scoreForLinesCleared(linesCleared, GRID);
    }

    checkGameOver() {
      if (this.gameOver) return;
      const anyFits = this.trayPieces.some((p) => this.canPieceFitAnywhere(p.shape.cells));
      if (!anyFits) {
        this.triggerGameOver();
      }
    }

    triggerGameOver() {
      this.gameOver = true;
      if (this.score > this.best) {
        this.best = this.score;
        localStorage.setItem(BEST_SCORE_KEY, String(this.best));
      }
      this.updateScoreUi();

      // TODO(ads): mostrar aquí el anuncio intersticial (Google AdSense/Ad Manager en
      // web; AdMob si se porta a Android) justo antes de exponer el overlay de
      // "Fin de la partida", respetando la frecuencia máxima recomendada por la red.
      if (this.finalScoreEl) this.finalScoreEl.textContent = String(this.score);
      if (this.overlayEl) this.overlayEl.classList.remove('hidden');
    }

    resetGame() {
      if (this.overlayEl) this.overlayEl.classList.add('hidden');

      this.trayPieces.forEach((p) => p.container.destroy());
      this.trayPieces = [];

      for (let r = 0; r < GRID; r++) {
        for (let c = 0; c < GRID; c++) {
          if (this.boardSprites[r][c]) {
            this.boardSprites[r][c].destroy();
            this.boardSprites[r][c] = null;
          }
          this.board[r][c] = null;
          this.bgCells[r][c].setFillStyle(0x232852);
        }
      }

      this.score = 0;
      this.gameOver = false;
      this.updateScoreUi();
      this.fillTray();
    }
  }

  const config = {
    type: Phaser.AUTO,
    parent: 'game-container',
    width: GAME_WIDTH,
    height: GAME_HEIGHT,
    backgroundColor: '#1b1f3b',
    // FIT escala el lienzo al contenedor sin deformarlo; Phaser corrige las coordenadas del toque.
    scale: { mode: Phaser.Scale.FIT, autoCenter: Phaser.Scale.CENTER_HORIZONTALLY },
    scene: [BoardScene]
  };

  window.addEventListener('DOMContentLoaded', () => {
    // eslint-disable-next-line no-new
    new Phaser.Game(config);
  });
})();
