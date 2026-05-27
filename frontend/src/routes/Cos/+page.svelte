<script>
  import { cart, removeFromCart, cartTotal } from '$lib/store/cart.svelte.js';

  async function finalizeazaComanda() {
    const response = await fetch('http://localhost:5000/checkout', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        cart
      })
    });

    const data = await response.json();
    if (data.success) {
      cart.length = 0;
    }

  }

</script>

<section class="section">
  <h1 class="section-title">Coș de cumpărături</h1>

  {#if cart.length === 0}
    <p>Coșul este gol.</p>
  {:else}

    {#each cart as item}
      <div class="produse-card-r">

        <h3>{item.denumire}</h3>

        <p>Cantitate: x{item.cantitate}</p>

        <p>
          Preț: {item.pret} RON × {item.cantitate}
        </p>

        <strong>Total: {item.pret * item.cantitate} RON</strong>

        <button class="btn" onclick={() => removeFromCart(item.id)}>
          Remove
        </button>

      </div>
    {/each}

    <h2>Total general: {cartTotal().toFixed(2)} RON</h2>

  {/if}

  <button class="btn" onclick={() => finalizeazaComanda()}>
  Finalizeaza comanda
  </button>

</section>