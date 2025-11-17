const tableBody = document.querySelector("#usersTable tbody");
const modal = new bootstrap.Modal(document.getElementById("userModal"));
const modalBody = document.getElementById("modalBody");

async function loadUsers() {
    const res = await fetch("/users");
    const users = await res.json();

    tableBody.innerHTML = "";

    users.forEach(user => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${user.id}</td>
            <td>${user.name}</td>
            <td>${user.email}</td>
        `;

        row.addEventListener("click", () => showUser(user.id));
        tableBody.appendChild(row);
    });
}

async function showUser(id) {
    const res = await fetch(`/users/${id}`);
    const data = await res.json();

    if (data.error) {
        modalBody.innerHTML = `<p class="text-danger">${data.error}</p>`;
    } else {
        modalBody.innerHTML = `
            <p><b>ID:</b> ${data.id}</p>
            <p><b>Имя:</b> ${data.name}</p>
            <p><b>Эл. почта:</b> ${data.email}</p>
        `;
    }

    modal.show();
}

document.getElementById("addUserForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const msg = document.getElementById("msg");

    const res = await fetch("/users", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({name, email})
    });

    const data = await res.json();

    if (res.status === 201) {
        msg.innerHTML = `<span class="text-success">${data.message}</span>`;
        document.getElementById("addUserForm").reset();
        loadUsers();
    } else {
        msg.innerHTML = `<span class="text-danger">${data.error}</span>`;
    }
});

loadUsers();