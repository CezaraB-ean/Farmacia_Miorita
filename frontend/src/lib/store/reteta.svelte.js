
export const reteta = $state([]);


export function addToReteta(product) {
  const existing = reteta.find(item => item.id === product.id_medicamente);

  if (existing) {
    existing.cantitate += 1;
    return;
  }

  reteta.push({
    id: product.id_medicamente,
    denumire: product.denumire,
    pret: Number(product.pret),
    cantitate: 1
  });
}

export function removeFromReteta(id) {
  const index = reteta.findIndex(item => item.id === id);

  if (index !== -1) {
    reteta.splice(index, 1);
  }
}

export function clearReteta() {
  reteta.length = 0;
}