<script>
  let { selectedCategory, onSelect } = $props();

  const categories = [
    "Medicamente",
    "Vitamine, minerale si suplimente",
    "Ingrijire personala",
    "Unguente si creme",
    "Diverse"
  ];
</script>

<nav class="category-navbar">
  {#each categories as category}
    <button
      class:selected={selectedCategory === category}
      onclick={() => onSelect(category)}
    >
      {category}
    </button>
  {/each}
</nav>

<style>
  .category-navbar {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 12px;
    padding: 16px 24px;
    background: var(--surface);
    overflow-x: auto;
    border-bottom: 1px solid var(--border);

  }

  button {
    background: transparent;
    border: 2px solid var(--accent);
    color: white;
    padding: 10px 18px;
    border-radius: 999px;
    cursor: pointer;
    transition: 0.3s ease;
    white-space: nowrap;
  }

  button:hover {
    background: var(--accent);
  }

  .selected {
    background: var(--accent);
    font-weight: bold;
  }
</style>