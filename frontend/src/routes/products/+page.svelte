<script>
  import CategoryNavbar from '$lib/components/CategoryNavbar.svelte';
  import { cart, addToCart, cartTotal } from '$lib/store/cart.svelte.js';
  import { reteta, addToReteta } from '$lib/store/reteta.svelte.js';
  import { user } from '$lib/store/auth.svelte.js'

  let selectedCategory = $state("Medicamente");
  let products = $state([]);

  async function loadProducts(category) {
    const res = await fetch(
      `http://localhost:5000/items?category=${category}`
    );

    const data = await res.json();

    products = data.map(product => ({
      ...product,
      pret: Number(product.pret)
    }));

  }

  // automatically runs when selectedCategory changes
  $effect(() => {
    loadProducts(selectedCategory);
  });

  function handleCategoryChange(category) {
    selectedCategory = category;
  }
</script>

{#if $user && $user.cif == null}
  <CategoryNavbar
    {selectedCategory}
    onSelect={handleCategoryChange}
  />
{/if}



<section class="section">
  {#if !$user}
        <h1 class="section-title">Trebuie sa va conectati pentru a vedea produsele!</h1>
        <div class="produse-grid" >
        <a class="btn" href="/Login">
                  Spre pagina de conectare
        </a>
        </div>
    {:else if $user.cif === null && $user.cif !== undefined}
      <h1 class="section-title">{selectedCategory}</h1>

      {#if cart.length > 0}
        <aside class="cart-dropdown">

        <div class="cart-header">
          <h3>Coșul tău</h3>
        </div>

        <div class="cart-items">
          {#each cart as item}
            <div class="cart-item">
              <div class="item-info">
                <strong>{item.denumire}</strong>
                <span>x{item.cantitate}</span>
              </div>

              <div class="item-price">
                {item.pret * item.cantitate} RON
              </div>
            </div>
          {/each}
        </div>

        <div class="cart-footer">
          <strong>Total: {cartTotal()} RON</strong>
        </div>

        </aside>
      {/if}

      <div class="produse-grid">
        {#each products as product}
          <div class="produse-card">
            <div class="produse-card-img">
              <img src={`/${product.imagine}`} alt={product.denumire} />
            </div>

            <div class="produse-card-body">
              <h3>{product.denumire}</h3>
              <p>{product.descriere}</p>
              <strong>{product.pret} RON</strong>

              <button class="btn" onclick={() => addToCart(product)}>
                  Adaugă în coș
              </button>

              <button class="btn" onclick={() => addToReteta(product)}>
                Adauga la reteta
              </button>
            </div>
          </div>
        {/each}
      </div>
    {:else if $user.cif !== null && $user.cif !== undefined }
      <h1 class="section-title">Produsele dumneavoastra</h1>

      <div class="produse-grid">
        {#each products as product}
          <div class="produse-card">
            <div class="produse-card-img">
              <img src={`/${product.imagine}`} alt={product.denumire} />
            </div>

            <div class="produse-card-body">
              <h3>{product.denumire}</h3>
              <p>{product.descriere}</p>
              <strong>{product.pret} RON</strong>


            </div>
          </div>
        {/each}
        <a class="btn" href="/products_add">
                  Adauga produs nou
        </a>
      </div>
    {/if}
</section>