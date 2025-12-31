<script>
	import Game from './Game.svelte';

	let { data } = $props();
</script>

<svelte:head>
	<title>Home</title>
	<meta name="description" content="Sudoku demo app" />
</svelte:head>

<section>
	<h1>
		Sudoku
	</h1>

	<h2>
		Use <strong>space</strong> to toggle notes, <strong>backspace/delete</strong> to clear cell, and
		enter numbers directly.
	</h2>

	<Game gameState={data.puzzle}/>
</section>

<style>
	section {
		display: flex;
		flex-direction: column;
		justify-content: center;
		align-items: center;
		flex: 0.6;
	}

	h1 {
		width: 100%;
	}

	.welcome {
		display: block;
		position: relative;
		width: 100%;
		height: 0;
		padding: 0 0 calc(100% * 495 / 2048) 0;
	}

	.welcome img {
		position: absolute;
		width: 100%;
		height: 100%;
		top: 0;
		display: block;
	}
</style>
