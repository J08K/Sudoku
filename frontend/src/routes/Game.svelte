<script>
    import Cell from './Cell.svelte';
    import { writable } from 'svelte/store';


    /**
     * @param {number} cellIdx
     */
    function highlightGrid(cellIdx) {
        
    }

    let { gameState } = $props();
    console.log("Starting Puzzle:", gameState);

    let tgtCell = writable(-1);

    /**
	 * @param {number} index
	 */
    tgtCell.subscribe((index) => {
        highlightGrid(index);
    });

    gameState.subscribe((state) => {
        console.log("Game State Updated:", state);
    });

    /**
     * @param {KeyboardEvent} event
     */
    function handleCellKeydown(event) {
        if (!(event.target instanceof HTMLInputElement)) return;

        // Make sure event is keydown event
        if (event.type !== 'keydown') return;

        const cellIdx = event.target.attributes.getNamedItem('data-cell-idx');
        if (!cellIdx) return;
        const index = Number(cellIdx.value);

        const key = event.key;

        const allowedKeys = ['1','2','3','4','5','6','7','8','9','Backspace','Delete',' '];
        if (!allowedKeys.includes(key)) {
            event.preventDefault();
            return;
        }

        // Handle number input
        if (key >= '1' && key <= '9') {
            event.target.value = key;
            gameState.update(state => {
                state[index] = key;
                return state;
            });
            event.preventDefault();
            return;
        }

        // Handle clear input
        if (key === 'Backspace' || key === 'Delete') {
            event.target.value = '';
            gameState.update(state => {
                state[index] = "";
                return state;
            });
            event.preventDefault();
            return;
        }

        // Handle toggle notes (space)
        // TODO
    }
</script>

<h3>Selected Cell: {$tgtCell}</h3>

<div class="game">
    {#each $gameState as _, index}
        <Cell cellIdx={index} value={$gameState[index] !== 0 ? $gameState[index] : ""} tgtCell={tgtCell} handleKeyDown={handleCellKeydown} highlight={false}/>
    {/each}
</div>

<style>
    .game {
        aspect-ratio: 1;
        width: 100%;

        display: grid;
        grid-template-columns: repeat(9, 1fr);
        grid-template-rows: repeat(9, 1fr);

        gap: 1px;

        max-width: 800px;

        border: 2px solid var(--color-border);
    }
</style>