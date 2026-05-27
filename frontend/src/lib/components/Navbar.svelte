<script>
  import { page } from '$app/state';
  import { cart, cartTotal, addToCart } from '$lib/store/cart.svelte.js'
  import { reteta, addToReteta } from '$lib/store/reteta.svelte.js'
  import { user } from '$lib/store/auth.svelte.js';
  const currentPath = $derived(page.url.pathname);

  function logout() {

        localStorage.removeItem("user");

        user.set(null);
    }

</script>

<nav class="navbar">
  <div class="nav-container">

    <a href="/" class="logo">
      Farmacia Miorița
    </a>

    <ul class="nav-links">
      {#if $user}
        {#if $user.cif !== null && $user.cif !== undefined}
          <li><a href="/">Acasă</a></li>
          <li><a href="/products">Adauga produse</a></li>
          <li><a href='/' onclick={() => logout()}>
                Log out
          </a></li>

        {:else}
          <li><a href="/">Acasă</a></li>
          <li><a href="/products">Produse</a></li>

          <li class="cart-wrapper">
            <a href="/Cos">Coșul meu</a>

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
                  <strong>Total: {cartTotal().toFixed(2)} RON</strong>
                </div>

              </aside>
            {/if}
          </li>

          <li class="cart-wrapper">
            <a href="/Reteta">Reteta</a>

              {#if reteta.length > 0}
                <aside class="cart-dropdown">

                  <div class="cart-header">
                    <h3>Reteta curenta</h3>
                  </div>

                  <div class="cart-items">
                    {#each reteta as item}
                      <div class="cart-item">
                        <div class="item-info">
                          <strong>{item.denumire}</strong>
                          <span>x{item.cantitate}</span>
                        </div>
                      </div>
                    {/each}
                  </div>

                </aside>
              {/if}
          </li>

          <li><a href='/' onclick={() => logout()}> Log out</a></li>
        {/if}
      {:else}
        {#if currentPath === '/'}

          <li><a href="/">Acasă</a></li>
          <li><a href="/products">Produse</a></li>
          <li><a href="#echipa">Echipa</a></li>
          <li><a href="/Cont">Creare cont</a></li>
          <li><a href="/Login">Login</a></li>

        {:else if currentPath === '/Cont'}
          <li><a href="/">Acasă</a></li>
          <li><a href="/Cont">Creare cont</a></li>

        {:else if currentPath === '/Cont_Partener' }
          <li><a href="/">Acasă</a></li>
          <li><a href="/Cont">Creare cont</a></li>
        {:else}
          <li><a href="/">Acasă</a></li>
          <li><a href="/products">Produse</a></li>

          <li class="cart-wrapper">
            <a href="/Cos">Coșul meu</a>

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
                  <strong>Total: {cartTotal().toFixed(2)} RON</strong>
                </div>

              </aside>
            {/if}
          </li>

          <li class="cart-wrapper">
            <a href="/Reteta">Reteta</a>

              {#if reteta.length > 0}
                <aside class="cart-dropdown">

                  <div class="cart-header">
                    <h3>Reteta curenta</h3>
                  </div>

                  <div class="cart-items">
                    {#each reteta as item}
                      <div class="cart-item">
                        <div class="item-info">
                          <strong>{item.denumire}</strong>
                          <span>x{item.cantitate}</span>
                        </div>
                      </div>
                    {/each}
                  </div>

                </aside>
              {/if}
          </li>
        {/if}
      {/if}
    </ul>
  </div>
</nav>