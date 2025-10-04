<script>
	export let sort_dir_value
	export let sort_by_value
</script>

<section>
	<div class="sort">
		<p>Sort By</p>
		<select name="sort_by" bind:value={sort_by_value}>
			<option value="">Some Option</option>
		</select>
		<select name="sort_dir" bind:value={sort_dir_value}>
			<option value="asc">Ascending</option>
			<option value="desc">Descending</option>
		</select>
	</div>
</section>

<style>
	section {
			width: 100%;
			max-width: 1200px;
			margin: 0 auto;
      padding: 0 1rem 1rem;
			font-size: small;
  }

	select {
			padding: 0.5rem 1rem;
			background-color: var(--background-secondary-color);
			border: 1px solid var(--border-color);
			border-radius: var(--border-radius);
			color: var(--text-color);
			outline: transparent;

			&:focus {
					border-color: var(--accent-color);
      }
	}

	.sort {
			display: flex;
			gap: 0.5rem;
			align-items: center;
	}
</style>