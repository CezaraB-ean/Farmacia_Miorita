<script>
  let denumire = $state("");
  let pret = $state("");
  let descriere = $state("");

  async function submitProduct() {

    const data = {
      denumire,
      pret,
      descriere
    };

    try {

      const response = await fetch("http://127.0.0.1:5000/add-product", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
      });

      const result = await response.json();

      alert(result.message);

      // optional reset form
      denumire = "";
      pret = "";
      descriere = "";

    } catch (error) {

      console.error(error);
      alert("Eroare la adaugarea produsului");

    }
  }
</script>

<div class="page-wrapper">
  <section class="creare_cont-section">

    <h2>Adaugă produs</h2>

    <form
      class="creare_cont-form"
      on:submit|preventDefault={submitProduct}
    >

      <div class="form-group">
        <label for="denumire">Denumire produs</label>

        <input
          type="text"
          bind:value={denumire}
          placeholder="Paracetamol"
          required
        />
      </div>

      <div class="form-group">
        <label for="pret">Preț</label>

        <input
          type="text"
          step="0.01"
          bind:value={pret}
          placeholder="25.99"
          required
        />
      </div>

      <div class="form-group">
        <label for="descriere">Descriere</label>

        <textarea
          bind:value={descriere}
          placeholder="Descriere produs..."
          required
        ></textarea>
      </div>

      <div class="form-actions">
        <button class="btn" type="submit">
          Adaugă produs
        </button>
      </div>

    </form>

  </section>
</div>