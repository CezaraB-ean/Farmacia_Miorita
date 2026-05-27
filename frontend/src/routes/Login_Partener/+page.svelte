<script>

    import { user } from "$lib/store/auth.svelte.js";

    let email = $state("");
    let parola = $state("");

    async function login() {

        const response = await fetch(
            "http://127.0.0.1:5000/login_partener",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    email,
                    parola
                })
            }
        );

        const data = await response.json();

        console.log(data)

        if (data.success) {

            localStorage.setItem(
                "user",
                JSON.stringify(data.user)
            );

            user.set(data.user);

            window.location.href = "/";

        } else {
            alert(data.message);
        }
    }

</script>

<div class="page-wrapper">

    <section class="creare_cont-section">

        <h2>Login parteneri</h2>

        <form class="creare_cont-form" on:submit|preventDefault={login}>
            <div class="form-group">
                <label>Email</label>
                <input type="email" bind:value={email} placeholder="d.v_srl@gmail.com" required/>
            </div>

            <div class="form-group">
                <label>Parola</label>
                <input type="password" bind:value={parola} placeholder="D.V_SRL1969" required/>
            </div>

            <button class="btn" type="submit">
                Login
            </button>
        </form>
    </section>

</div>