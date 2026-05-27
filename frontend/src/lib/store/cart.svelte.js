export const cart = $state([]);

export function addToCart(product) {

  const existing = cart.find(
    item => item.id === product.id_medicamente
  );

  if (existing) {
    existing.cantitate += 1;
    return;
  }

  // VERY IMPORTANT:
  // create a NEW object copy
  cart.push({
    id: product.id_medicamente,
    denumire: product.denumire,
    pret: Number(product.pret),
    imagine: product.imagine,
    cantitate: 1
  });
}

export function removeFromCart(id) {
  const index = cart.findIndex(
    item => item.id === id
  );

  if (index !== -1) {
    cart.splice(index, 1);
  }
}

export function cartTotal() {
  return cart.reduce(
    (sum, item) =>
      sum + item.pret * item.cantitate,
    0
  );
}