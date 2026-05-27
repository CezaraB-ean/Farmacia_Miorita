const BASE_URL = "http://localhost:5000";

export async function createUser(data) {
  const res = await fetch(`${BASE_URL}/items`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });

  return res.json();
}

export async function verificaStoc(id_farmacie, items) {
  const res = await fetch('http://localhost:5000/verifica-stoc', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      id_farmacie,
      items
    })
  });

  return await res.json();
}