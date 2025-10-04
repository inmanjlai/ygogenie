<script>
	export let fieldName = ""
	export let filterKey = ""
</script>

<div>
	<label for="type">{fieldName}</label>
	<input type="text" name={filterKey} placeholder={fieldName} />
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

        input {
            width: 100%;
            padding: 0.5rem 1rem;
            background-color: var(--background-primary-color);
            color: var(--text-color);
            border-radius: var(--border-radius);
            border: 1px solid var(--border-color);
            cursor: pointer;
            transition: border-color 0.2s;
						outline: transparent;

            &:focus {
                border-color: var(--accent-color);
            }
        }

    }
</style>