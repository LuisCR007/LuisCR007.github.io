/**
 * Block Merge — lógica pura del tablero (sin Phaser, sin DOM).
 *
 * Se separó de `game.js` para poder probarla con Node sin necesitar un
 * navegador ni la librería Phaser. No importa nada; no toca `window` salvo
 * para exponerse como `window.BoardLogic` cuando se carga por <script>.
 */
(function (root, factory) {
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = factory();
  } else {
    root.BoardLogic = factory();
  }
})(typeof window !== 'undefined' ? window : this, function () {
  'use strict';

  /** Crea un tablero GRID x GRID vacío (todas las celdas en null). */
  function createEmptyBoard(gridSize) {
    return Array.from({ length: gridSize }, () => Array(gridSize).fill(null));
  }

  /** ¿La pieza (celdas relativas) cabe en (anchorRow, anchorCol) sin salirse ni solaparse? */
  function canPlaceAt(cells, anchorRow, anchorCol, board, gridSize) {
    return cells.every(([cx, cy]) => {
      const r = anchorRow + cy;
      const c = anchorCol + cx;
      return r >= 0 && r < gridSize && c >= 0 && c < gridSize && board[r][c] === null;
    });
  }

  /** ¿Existe alguna posición del tablero donde la pieza quepa? */
  function canPieceFitAnywhere(cells, board, gridSize) {
    for (let r = 0; r < gridSize; r++) {
      for (let c = 0; c < gridSize; c++) {
        if (canPlaceAt(cells, r, c, board, gridSize)) return true;
      }
    }
    return false;
  }

  /** Filas y columnas completamente llenas (ninguna celda null) en el tablero actual. */
  function findFullLines(board, gridSize) {
    const fullRows = [];
    const fullCols = [];

    for (let r = 0; r < gridSize; r++) {
      if (board[r].every((cell) => cell !== null)) fullRows.push(r);
    }
    for (let c = 0; c < gridSize; c++) {
      let full = true;
      for (let r = 0; r < gridSize; r++) {
        if (board[r][c] === null) {
          full = false;
          break;
        }
      }
      if (full) fullCols.push(c);
    }

    return { fullRows, fullCols };
  }

  /**
   * Puntos por despejar líneas: base = líneas * GRID * 10, más un bonus de
   * combo si se despeja más de una línea a la vez.
   */
  function scoreForLinesCleared(linesCleared, gridSize) {
    const basePoints = linesCleared * gridSize * 10;
    const comboBonus = linesCleared > 1 ? (linesCleared - 1) * 40 : 0;
    return basePoints + comboBonus;
  }

  /**
   * Calcula el conjunto de celdas ("r,c") a despejar dadas filas/columnas
   * completas. No muta el tablero — quien llama decide cómo animar/limpiar.
   */
  function cellsToClearFor(fullRows, fullCols, gridSize) {
    const cellsToClear = new Set();
    fullRows.forEach((r) => {
      for (let c = 0; c < gridSize; c++) cellsToClear.add(`${r},${c}`);
    });
    fullCols.forEach((c) => {
      for (let r = 0; r < gridSize; r++) cellsToClear.add(`${r},${c}`);
    });
    return cellsToClear;
  }

  return {
    createEmptyBoard,
    canPlaceAt,
    canPieceFitAnywhere,
    findFullLines,
    scoreForLinesCleared,
    cellsToClearFor
  };
});
