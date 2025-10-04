<script>
	export let fieldName = ""
	export let options = []
	export let filterKey = ""
	export let value = ""

</script>

<div>
	<label for="type">{fieldName}</label>
			<select name={filterKey} bind:value={value}>
				<option value="">Select {fieldName}</option>
				{#each options as type}
					<option value={type.toLowerCase()}>{type}</option>
				{/each}
	</select>
</div>

<style>
	div {
			display: flex;
			width: 100%;
			gap: 0.5rem;
			flex-direction: column;

			label {
					text-transform: uppercase;
					font-weight: 600;
			}

			select {
					width: 100%;
					padding: 0.5rem 1rem;
					background-color: var(--background-primary-color);
					color: var(--text-color);
					border-radius: var(--border-radius);
					border: 1px solid var(--border-color);
					cursor: pointer;
					transition: border-color 0.2s;

					&:focus {
							border-color: var(--accent-color);
					}
			}

	}
</style>