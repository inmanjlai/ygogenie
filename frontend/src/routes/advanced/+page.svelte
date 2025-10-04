<script>
	import {PUBLIC_API_URL} from '$env/static/public';
	import { goto } from "$app/navigation";
	import { onMount } from 'svelte';
	import SearchHeader from '$lib/components/SearchHeader.svelte';
	import AdvancedSelectField from '$lib/components/AdvancedSelectField.svelte';
	import AdvancedInputField from '$lib/components/AdvancedInputField.svelte';
	import AdvancedIntegerField from '$lib/components/AdvancedIntegerField.svelte';
	import LinkMarkerField from '$lib/components/LinkMarkerField.svelte';

	let selectedCardType = "";
	let selectedFrameType = "";

	const operatorMapping = {
		"atk": "",
		"def": "",
		"lr": "",
		"price": "",
	}

	let races = [];
	let spellTrapTypes = [];
	let archetypes = [];
	let cardTypes = [];
	let monsterSubTypes = [];
	let attributes = []
	let frames = []
	let formats = []

	onMount(async () => {
		const res = await fetch(`${PUBLIC_API_URL}/api/dropdown-data`);
		const data = await res.json();

		cardTypes = data.card_types;
		races = data.monster_races;
		spellTrapTypes = data.spell_trap_types;
		archetypes = data.archetypes;
		attributes = data.attributes;
		formats = data.formats;
		monsterSubTypes = data.monster_subtypes;
		frames = data.frame_types.map((frame) => {
			let split = frame.split("_")
			let capsSplit = split.map((word) => {
				return word.slice(0, 1).toUpperCase() + word.slice(1, word.length);
			})
			return capsSplit.join(" ");
		})


	});

	function clearAdvancedForm() {
		const form = document.getElementById("advancedSearchForm");
		form.reset();
	}

	function buildAdvancedSearch() {
		const filters = [];

		const form = new FormData(document.getElementById("advancedSearchForm"));
		for (const [name, value] of form.entries()) {
			if (value) {
				console.log(name)
				console.log(operatorMapping[name])
				console.log(operatorMapping[name] !== undefined)
				console.log(operatorMapping)
				if (operatorMapping[name] !== undefined) filters.push(`${name}:${operatorMapping[name]}${value}`)
				else filters.push(`${name}:${value}`);
			}
		}

		const paramString = filters.join('+');
		goto(`/search?q=${paramString}`);
	}
</script>

<SearchHeader span_content="Advanced Search" show_searchbar={false} />
<main>
	<form on:submit|preventDefault={buildAdvancedSearch} id="advancedSearchForm">

		<section>
			<h3>Basic Information</h3>
			<div>
				<AdvancedInputField fieldName="Card Name" filterKey="name" />
				<AdvancedSelectField fieldName="Card Type" options={cardTypes} filterKey="type" bind:value={selectedCardType} />
				<AdvancedInputField fieldName="Effect Text" filterKey="text" />
				<AdvancedSelectField fieldName="Frame" options={frames} filterKey="frame" bind:value={selectedFrameType} />
				<AdvancedSelectField fieldName="Archetype" options={archetypes} filterKey="archetype" />
			</div>
		</section>

		{#if selectedCardType.toLowerCase() === "monster"}
			<section class="monster-section">
				<h3>Monster Attributes</h3>
				<div>
					<AdvancedIntegerField fieldName="Attack" filterKey="atk" bind:value={operatorMapping["atk"]} />
					<AdvancedIntegerField fieldName="Defense" filterKey="def" bind:value={operatorMapping["def"]} />
					{#if selectedFrameType === "link"}
						<AdvancedIntegerField fieldName="Link Rating" filterKey="lr" bind:value={operatorMapping["lr"]} />
						<LinkMarkerField />
					{/if}
					<AdvancedSelectField fieldName="Monster Type" options={races} filterKey="race"/>
					<AdvancedSelectField fieldName="Monster Subtype" options={monsterSubTypes} filterKey="typeline"/>
					<AdvancedSelectField fieldName="Monster Attribute" options={attributes} filterKey="attribute"/>
				</div>
			</section>
		{/if}


		{#if selectedCardType.toLowerCase() === "spell"}
			<section>
				<h3>Spell Attributes</h3>
				<div>
					<AdvancedSelectField fieldName="Spell Type" options={spellTrapTypes} filterKey="st"/>
				</div>
			</section>
		{/if}

		{#if selectedCardType.toLowerCase() === "trap"}
			<section>
				<h3>Trap Attributes</h3>
				<div>
					<AdvancedSelectField fieldName="Trap Type" options={spellTrapTypes} filterKey="st"/>
				</div>
			</section>
		{/if}

		<section>
			<h3>Sets & Advanced</h3>
			<div>
				<AdvancedInputField fieldName="Card Set" filterKey="set" />
				<AdvancedSelectField fieldName="Format" options={formats} filterKey="format" />
				<AdvancedInputField fieldName="Konami ID" filterKey="konami_id" />
				<AdvancedIntegerField fieldName="Price" filterKey="price" bind:value={operatorMapping["price"]} />
			</div>
		</section>

		<footer>
			<button>Clear Filters</button>
			<button>Search</button>
		</footer>
	</form>
</main>

<style>
	main {
			padding: 1rem;
			width: 100%;
			margin: 0 auto;
			max-width: 1200px;

			display: flex;
			gap: 1rem;
	}

	form {
			width: 100%;
			display: flex;
			flex-direction: column;
			gap: 1rem;
	}

	section {
			width: 100%;
			background-color: var(--background-secondary-color);
			border-radius: var(--border-radius);
			padding: 1rem;
			border: 1px solid var(--border-color);
			display: flex;
			flex-direction: column;
			gap: 1rem;

			h3 {
					color: var(--accent-color);
					border-bottom: 1px solid var(--border-color);
					padding-bottom: 1rem;
					text-transform: uppercase;
			}

			div {
				display: grid;
				grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
				gap: 1rem;
			}
	}

	.split-section {
			display: flex;
			gap: 1rem;
	}

	footer {
			width: 100%;
			display: flex;
			align-items: center;
			gap: 1rem;

			button {
					width: 100%;
					padding: 0.5rem;
					border: 1px solid var(--border-color);
					background-color: var(--background-secondary-color);
					color: var(--text-color);
					transition: border-color 0.2s;
					cursor: pointer;
					border-radius: var(--border-radius);
					font-family: 'Poppins', sans-serif;

					&:hover {
							border-color: var(--accent-color);
					}

					/*&:last-child {*/
					/*		background-color: var(--accent-color);*/
					/*		color: var(--background-primary-color);*/
					/*		border-color: var(--accent-color);*/
					/*}*/
			}
	}
</style>