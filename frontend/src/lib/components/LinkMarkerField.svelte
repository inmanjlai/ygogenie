<script>
	export let directionsString = ""
	let linkMarkerDirections = []

	function handleClick(event) {
		if (linkMarkerDirections.includes(event.currentTarget.dataset.direction)) {
			let idx = linkMarkerDirections.indexOf(event.currentTarget.dataset.direction)
			linkMarkerDirections.splice(idx, 1)
		} else {
			linkMarkerDirections.push(event.currentTarget.dataset.direction)
		}

		linkMarkerDirections = [...linkMarkerDirections]
		directionsString = linkMarkerDirections.join(",")
	}
</script>

<svelte:head>
	<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200&icon_names=play_arrow" />
</svelte:head>

<section>
	<h3>Link Markers</h3>
	<div>
		<button class:toggled={linkMarkerDirections.includes("Top-Left")} data-direction="Top-Left" on:click|preventDefault={handleClick}>
			<span class="material-symbols-rounded">play_arrow</span>
		</button>

		<button class:toggled={linkMarkerDirections.includes("Top")} data-direction="Top" on:click|preventDefault={handleClick}>
			<span class="material-symbols-rounded">play_arrow</span>
		</button>
		<button class:toggled={linkMarkerDirections.includes("Top-Right")} data-direction="Top-Right" on:click|preventDefault={handleClick}>
			<span class="material-symbols-rounded">play_arrow</span>
		</button>
		<button class:toggled={linkMarkerDirections.includes("Left")} data-direction="Left" on:click|preventDefault={handleClick}>
			<span class="material-symbols-rounded">play_arrow</span>
		</button>
		<button disabled data-direction="" on:click|preventDefault={handleClick}>
<!--			<span class="material-symbols-rounded">play_arrow</span>-->
		</button>
		<button class:toggled={linkMarkerDirections.includes("Right")} data-direction="Right" on:click|preventDefault={handleClick}>
			<span class="material-symbols-rounded">play_arrow</span>
		</button>
		<button class:toggled={linkMarkerDirections.includes("Bottom-Left")} data-direction="Bottom-Left" on:click|preventDefault={handleClick}>
			<span class="material-symbols-rounded">play_arrow</span>
		</button>
		<button class:toggled={linkMarkerDirections.includes("Bottom")} data-direction="Bottom" on:click|preventDefault={handleClick}>
			<span class="material-symbols-rounded">play_arrow</span>
		</button>
		<button class:toggled={linkMarkerDirections.includes("Bottom-Right")} data-direction="Bottom-Right" on:click|preventDefault={handleClick}>
			<span class="material-symbols-rounded">play_arrow</span>
		</button>
	</div>
</section>

<style>
	.material-symbols-rounded {
			font-variation-settings:
				"FILL" 1,      /* 1 = filled, 0 = outlined */
				"wght" 400,    /* weight/thickness */
				"GRAD" 0;      /* grade, usually 0 */
			font-size: 40px;
	}
	section {
			display: flex;
			flex-direction: column;
			gap: 0.5rem;

			div {
				display: grid;
          grid-template-columns: repeat(3, 1fr);
          grid-template-rows: repeat(3, 1fr);
					gap: 0.25rem;
			}

			span {
					display: flex;
					align-items: center;
					justify-content: center;
			}
	}

	button {
			border: 1px solid var(--border-color);
			border-radius: var(--border-radius);
			background-color: var(--background-primary-color);
			color: var(--text-color);
			transition: border-color 0.2s, color 0.2s, background-color 0.2s;
			cursor: pointer;
			aspect-ratio: 1/1;
			font-size: 36px;

			span {
					fill: 1;
			}

			&:hover {
					border-color: var(--accent-color);
					color: var(--accent-color);
			}

			&:disabled {
					border: none;
					cursor: auto;
					pointer-events: none;
					background-color: var(--background-secondary-color);
			}
	}

  .toggled {
      background-color: var(--accent-color);

			.material-symbols-rounded {
				color: var(--background-primary-color);
			}
      color: var(--accent-color);
			border-color: var(--accent-color);
  }

	button[data-direction="Top-Left"] {
			span {
					rotate: -135deg;
			}
	}
  button[data-direction="Top"] {
      span {
          rotate: -90deg;
      }
  }
  button[data-direction="Top-Right"] {
      span {
          rotate: -45deg;
      }
  }
  button[data-direction="Right"] {
      span {
          rotate: 0deg;
      }
  }
  button[data-direction="Bottom-Right"] {
      span {
          rotate: 45deg;
      }
  }
  button[data-direction="Bottom"] {
      span {
          rotate: 90deg;
      }
  }
  button[data-direction="Bottom-Left"] {
      span {
          rotate: 135deg;
      }
  }
  button[data-direction="Left"] {
      span {
          rotate: 180deg;
      }
  }
</style>