<script>
  let nume = $state("");
  let prenume = $state("");
  let email = $state("");
  let telefon = $state("");
  let localitate = $state("");
  let judet = $state("");
  let cnp = $state("");
  let parola = $state("");

  async function submitAccount() {

    const data = {
        nume,
        prenume,
        email,
        telefon,
        localitate,
        judet,
        cnp,
        parola
    };
      try {

            const response = await fetch("http://127.0.0.1:5000/create-user", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(data)
            });
            console.log(data)
            const result = await response.json();

            alert(result.message);

        } catch (error) {
            console.error(error);
            alert("Eroare la creare cont");
        }
      }

</script>

<div class="page-wrapper">
    <section class="creare_cont-section">
      <h2>Creare cont</h2>

      <form class="creare_cont-form">

        <div class="form-row">
          <div class="form-group">
            <label for="prenume">Prenume</label>
            <input type="text" bind:value={prenume} placeholder="Ion Claudiu" required />
          </div>

          <div class="form-group">
            <label for="nume">Nume</label>
            <input type="text" bind:value={nume} placeholder="Vand Dama" required />
          </div>
        </div>

        <div class="form-row">
          <div class="form-group">
            <label for="email">Email</label>
            <input type="email" bind:value={email} placeholder="contact@miorita.com" required />

          </div>

          <div class="form-group">
            <label for="telefon">Nr. telefon</label>
            <input type="text" bind:value={telefon} pattern="^[0-9]{10}$" placeholder="0123456789" required />
          </div>
        </div>

        <div class="form-row">
          <div class="form-group">
            <label for="localitate">Localitate</label>
            <input type="text" bind:value={localitate} placeholder="Baia Mare" required />
          </div>

          <div class="form-group">
            <label for="judet">Judet</label>
            <input type="text" bind:value={judet} placeholder="Maramureș" required />
          </div>
        </div>

        <div class="form-row">
          <div class="form-group">
            <label for="cnp">CNP</label>
            <input type="tel" bind:value={cnp} pattern="^[0-9]{13}$" placeholder="1920720295807" required />
          </div>

          <div class="form-group">
            <label for="parola">Parola</label>
            <input type="text" bind:value={parola} placeholder="NotJeanClaudeVanDamme1" required />
          </div>
        </div>

      </form>
    </section>
</div>
<div class="form-actions">
  <button class="btn" onclick={() => submitAccount()}>
    Creeaza cont
  </button>

  <a href="/Cont_Partener">
  <button class="btn">Devin-o partener!</button>
  </a>
</div>