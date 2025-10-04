<script>
	import { PUBLIC_API_URL } from "$env/static/public";
	import { page } from '$app/stores';
	import SearchHeader from '$lib/components/SearchHeader.svelte';
	import ResultsPageCardItem from '$lib/components/ResultsPageCardItem.svelte';
	import DisplayOptions from '$lib/components/DisplayOptions.svelte';

	let results = [];
	let total = 0;
	let pages = 0;
	let currentPage = 1;
	let query = "";

	$: query = $page.url.searchParams.get('q') || "";

	async function loadPage(pageNumber = 1) {
		if (!query) return;

		const res = await fetch(`${PUBLIC_API_URL}/cards?query=${encodeURIComponent(query)}&page=${pageNumber}`);
		const data = await res.json();

		results = data.cards;
		total = data.total;
		pages = data.pages;
		currentPage = data.page;
	}

	$: if (query) {
		loadPage(1)
	}
</script>

<SearchHeader span_content="{total} Cards found"/>

<DisplayOptions />

<main>
	{#if results.length > 0}
	<section>
		{#each results as card}
			<ResultsPageCardItem card={card} />
		{/each}
	</section>

<!-- pagination controls -->
		<div class="pagination">
			<button on:click={() => loadPage(currentPage - 1)} disabled={currentPage === 1}>Prev</button>
			<span>Page {currentPage} of {pages}</span>
			<button on:click={() => loadPage(currentPage + 1)} disabled={currentPage === pages}>Next</button>
		</div>

	{:else}
		<h2>No results found.</h2>
	{/if}
</main>

<style>
		main {
				width: 100%;
				max-width: 1200px;
				margin: 0 auto;
				padding: 1rem;

				section {
						display: grid;
            grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
						gap: 1rem;
				}

			.pagination {
					padding: 1rem;
					width: 100%;
					display: flex;
					gap: 1rem;
					align-items: center;
					justify-content: center;
					font-size: small;
					font-weight: 600;

					button {
							color: var(--text-secondary-color);
							background-color: var(--background-secondary-color);
							border: 2px solid var(--border-color);
							border-radius: var(--border-radius);
							padding: 0.5rem 1rem;
              cursor: pointer;

							&:disabled {
                  background-color: var(--background-primary-color);
                  border-color: var(--background-secondary-color);
              }

							&:not(:disabled):hover {
									border-color: var(--accent-color);
									color: var(--accent-color);
							}
					}
			}
		}
</style>


