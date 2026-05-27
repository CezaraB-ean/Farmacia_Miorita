<script>
  let name = "";
  let password = "";
  let phone = "";
  let email = "";
  let varsta = "";

  async function submitForm() {
    const res = await fetch("http://localhost:5000/items", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        name,
        password,
        phone,
        email,
        varsta
      })
    });

    const data = await res.json();
    console.log("Server response:", data);
  }
</script>
<section id="creare_cont" class="form">

<h1>Creare cont</h1>

<form class="form-group"on:submit|preventDefault={submitForm}>
  <input bind:value={name} placeholder="Nume utilizator" />
  <input bind:value={password} placeholder="Parola" type="password" />
  <input bind:value={phone} placeholder="Telefon" />
  <input bind:value={email} placeholder="Email" />


  <button class="btn" type="submit">Creare cont</button>
</form>

</section>