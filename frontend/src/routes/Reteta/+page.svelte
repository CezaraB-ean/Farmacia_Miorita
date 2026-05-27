<script>
  import { reteta, addToReteta, removeFromReteta } from '$lib/store/reteta.svelte.js'
  import { verificaStoc } from '$lib/api.js';
  import { onMount } from 'svelte';
let farmacii = $state([]);
let selectedFarmacie = $state(null);

onMount(async () => {
  const res = await fetch('http://localhost:5000/farmacii');
  farmacii = await res.json();
});

async function finalizeazaReteta() {

  // pharmacy not selected
  if (!selectedFarmacie) {
    alert("Selectează o farmacie");
    return;
  }

  try {

    const verificareRes = await fetch(
      'http://localhost:5000/verifica-stoc',
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          id_farmacie: selectedFarmacie,
          items: reteta
        })
      }
    );

    const verificareData = await verificareRes.json();

    // stock validation failed
    if (!verificareData.success) {
      alert(verificareData.message);
      return;
    }

    const res = await fetch('http://localhost:5000/reteta', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        id_farmacie: selectedFarmacie,
        id_utilizator: 1,
        items: reteta
      })
    });

    const data = await res.json();

    if (data.success) {
      alert("Rezervare realizată cu succes");
      reteta.length = 0;
    } else {
      alert(data.message || "Eroare la rezervare");
    }

  } catch (err) {
    console.error(err);
    alert("Eroare de conexiune cu serverul");
  }
}

</script>


<section class="section">
  <h1 class="section-title">Reteta curenta</h1>

  {#if reteta.length === 0}
    <p>Nu exista produse pe reteta curenta.</p>
  {:else}

    {#each reteta as item}
      <div class="produse-card-r">

        <h3>{item.denumire}</h3>

        <p>Cantitate: x{item.cantitate}</p>

        <button class="btn" onclick={() => removeFromReteta(item.id)}>
          Remove
        </button>

      </div>
    {/each}

    <div class="form-group">

      <label2 for="farmacie">Farmacie</label2>

      <select
        id="farmacie"
        bind:value={selectedFarmacie}
      >
        <option value="">
          Selecteaza o farmacie
        </option>

        {#each farmacii as f (f.id_farmacie)}
          <option value={f.id_farmacie}>
            {f.denumire}
          </option>
        {/each}
      </select>
    </div>


  {/if}

  <button class="btn" onclick={() => finalizeazaReteta()}>
  Finalizeaza reteta
  </button>

</section>