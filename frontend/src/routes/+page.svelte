<script>
	import {goto} from '$app/navigation';
	import search from '$lib/helpers/search.js'

	let query = "";

	function handleSubmit(event) {
		if (!query.trim()) return;

		query = search(query);
		goto(`/search?q=${query}`);
	}
</script>

<main>
    <form on:submit|preventDefault={handleSubmit}>
        <h1>Genie <span>YGO Search</span></h1>
        <div>
            <input type="text" placeholder="SEARCH CARDS..." bind:value={query} />
            <button type="submit">SEARCH</button>
        </div>
        <div class="below-form-buttons">
            <div class="button">
                <span class="material-icons-round">info</span> 
                <a href="/syntax-guide">  Syntax Guide</a>
            </div>
            <div class="button">
                <span class="material-icons-round">tune</span> 
                <a href="/advanced">Advanced Search</a>
            </div>
        </div>
    </form>
</main>

<style>
    main {
        height: 100%;
        width: 100%;
        display: flex;
        justify-content: center;
        align-items: center;
    }

    
    form {
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
        width: 100%;
        max-width: 750px;
        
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
				form { padding: 0 1rem; }
				form, form input, form button {
            font-size: small;
				}
    }
</style>