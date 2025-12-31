<script>
    let { cellIdx, value, tgtCell, handleKeyDown, highlight } = $props();
</script>

<div class={highlight ? 'cell highlight' : 'cell'} id="cell-{cellIdx}">
    <input data-cell-idx={cellIdx} type="number" min="1" max="9" value={value} onclick={() => tgtCell.set(cellIdx)} onkeydown={handleKeyDown} />
</div>

<style>
    .cell {
        border: 1px solid var(--color-border);
        box-sizing: border-box;
        display: flex;
        justify-content: center;
        align-items: center;

        background: var(--color-bg-2);
    }
    
    .cell:nth-child(3n) {
        border-right: 2px solid var(--color-border);
    }

    .cell:nth-child(n + 19):nth-child(-n + 27) {
        border-bottom: 2px solid var(--color-border);
    }

    .cell:nth-child(n + 46):nth-child(-n + 54) {
        border-bottom: 2px solid var(--color-border);
    }

    .cell input {
        width: 100%;
        height: 100%;
        border: none;
        text-align: center;
        font-size: 2rem;
        background-color: transparent;
        color: var(--color-text);
    }

    .cell input:focus {
        outline: none;
        background-color: var(--color-bg-1);
    }

    input::-webkit-outer-spin-button,
    input::-webkit-inner-spin-button {
        /* display: none; <- Crashes Chrome on hover */
        -webkit-appearance: none;
        margin: 0; /* <-- Apparently some margin are still there even though it's hidden */
    }

    input[type=number] {
        -moz-appearance:textfield; /* Firefox */
    }
</style>