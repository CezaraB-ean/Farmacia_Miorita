    document.addEventListener("DOMContentLoaded", function() {
    document.getElementById("creare_cont").addEventListener("submit", function(e) {
        e.preventDefault();

        const formData = {
            name: document.getElementById("name").value,
            password: document.getElementById("password").value,
            phone: document.getElementById("phone").value,
            email: document.getElementById("email").value,
            varsta: document.getElementById("varsta").value
        };

        fetch("/items", {
        method: "POST",
        headers: {
        "Content-Type": "application/json"
        },
        body: JSON.stringify(formData)
        })
        .then(res => res.json())
        .then(data => console.log(data))
        .catch(err => console.error(err));
    });
});