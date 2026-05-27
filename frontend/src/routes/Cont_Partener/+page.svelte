<script>
  let denumire = $state("");
  let cif = $state("");
  let judet = $state("");
  let localitate = $state("");
  let adresa = $state("");
  let email = $state("");
  let parola = $state("");

  async function submitPartener() {

    const data = {
        denumire,
        cif,
        judet,
        localitate,
        adresa,
        email,
        parola
    };

    try {

        const response = await fetch("http://127.0.0.1:5000/create-partner", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        alert(result.message);

    } catch (error) {
        console.error(error);
        alert("Eroare la trimiterea cererii");
    }
  }

</script>

<div class="page-wrapper">
    <section class="creare_cont-section">
      <h2>Devin-o partener</h2>

      <form class="creare_cont-form">

        <div class="form-row">
          <div class="form-group">
            <label for="denumire">Denumire</label>
            <input type="text" bind:value={denumire} placeholder="Doru Vanatoru SRL" required />
          </div>

          <div class="form-group">
            <label for="cif">CIF</label>
            <input type="text" bind:value={cif} pattern="RO[0-9]{3,10}" placeholder="RO12345678" required />
          </div>
        </div>

        <div class="form-row">
          <div class="form-group">
            <label for="judet">Judet</label>
            <input type="text" bind:value={judet} placeholder="Maramureș" required />
          </div>

          <div class="form-group">
            <label for="localitate">Localitate</label>
            <input type="text" bind:value={localitate} placeholder="Baia Mare" required />
          </div>
        </div>

        <div class="form-row">
          <div class="form-group" style="flex: 1;">
            <label for="adresa">Adresa</label>
            <input type="text" bind:value={adresa} placeholder="Strada Oilor 10, Fieni 135100" required />
          </div>
        </div>

        <div class="form-row">
          <div class="form-group">
            <label for="email">Email</label>
            <input type="email" bind:value={email} placeholder="doru.vanatoru@gmail.com" required />
          </div>

          <div class="form-group">
          <label for="parola">Parola</label>
            <input type="password" bind:value={parola} placeholder="DoruVanatoru1969" required />
          </div>
        </div>

      </form>
    </section>
</div>
<div class="form-actions">
  <button class="btn" onclick={() => submitPartener()}>
    Trimite cererea
  </button>
</div>