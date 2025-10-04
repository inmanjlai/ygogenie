<script>
	export let card; // expects a card object with image, name, type, atk, def, etc.
</script>

<div class="card">
	<img src={card.image_url} alt={card.name} />
	<div class="card-info">
		<p>{card.name}</p>
	</div>
</div>

<style>
    .card {
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
        color: var(--text-secondary-color);
        font-size: small;
        text-align: center;
    }

    img {
        border: 2px solid var(--border-color);
        border-radius: var(--border-radius);
				transition: border-color 0.2s;

				&:hover {
						border: 2px solid var(--accent-color);
				}
    }

    .card-info {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
				min-height: 2.5rem;
    }
</style>
