<script>
	import { goto } from '$app/navigation';
	import search from '$lib/helpers/search.js';

	let query = '';
	export let span_content = '';
	export let show_searchbar = true;

	function handleSubmit(event) {
		if (!query.trim()) return;

		query = search(query);
		goto(`/search?q=${query}`);
	}
</script>

<header>
	<form on:submit|preventDefault={handleSubmit}>
		<h1><a href="/">Genie</a> <span>{span_content ? span_content : "YGO Search"}</span></h1>
		{#if show_searchbar}
			<div>
				<input type="text" placeholder="SEARCH CARDS..." bind:value={query} />
				<button type="submit">SEARCH</button>
			</div>
			<div class="below-form-buttons">
				<div class="button">
					<span class="material-icons-round">info</span>
					<a href="/syntax-guide"> Syntax Guide</a>
				</div>
				<div class="button">
					<span class="material-icons-round">tune</span>
					<a href="/advanced">Advanced Search</a>
				</div>
			</div>
		{/if}
	</form>
</header>

<style>
    form {
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
        width: 100%;
        padding: 1rem;
        max-width: 1200px;
        margin: 0 auto;

        h1 {
            text-transform: uppercase;

            span {
                color: var(--border-color)
            }
        }

        div {
            display: flex;
        }

        input {
            width: 100%;
            padding: 0.5rem 1rem;
            font-size: 1rem;
            border: 2px solid var(--border-color);
            border-right: none;
            border-radius: var(--border-radius) 0 0 var(--border-radius);
            outline: transparent;

            &:focus-visible {
                border-color: var(--accent-color);
            }
        }

        button {
            padding: 0.5rem 1rem;
            font-size: 1rem;
            border: 2px solid var(--accent-color);
            border-left: none;
            border-radius: 0 var(--border-radius) var(--border-radius) 0;
            background-color: var(--accent-color);
            color: var(--button-text-color);
            cursor: pointer;
            font-weight: 600;
        }

        .below-form-buttons {
            margin-top: 0.5rem;
            gap: 1rem;
            font-size: 0.875rem;
            color: var(--text-secondary-color);

            a {
                display: flex;
                gap: 0.5rem;
                text-decoration: none;

                &:hover {
                    text-decoration: underline;
                }
            }

            .button {
                display: flex;
                gap: 0.25rem;
            }
        }
    }

    @media screen and (max-width: 900px) {
        form, form input, form button {
            font-size: small;
        }
    }
</style>