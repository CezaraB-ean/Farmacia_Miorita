import { writable } from "svelte/store";

let storedUser = null;

if (typeof localStorage !== "undefined") {

    const data = localStorage.getItem("user");

    if (data) {
        storedUser = JSON.parse(data);
    }
}

export const user = writable(storedUser);