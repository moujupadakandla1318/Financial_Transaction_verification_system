const form = document.getElementById("transaction-form");
const resultBox = document.getElementById("result");
const historyBody = document.getElementById("history-body");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const payload = {
        sender: document.getElementById("sender").value.trim(),
        receiver: document.getElementById("receiver").value.trim(),
        amount: Number(document.getElementById("amount").value)
    };

    try {
        const response = await fetch("/api/verify", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(payload)
        });
        const data = await response.json();

        if (!response.ok) {
            resultBox.textContent = data.error || "Unable to verify transaction.";
            return;
        }

        resultBox.textContent =
            `Transaction #${data.transaction_id}: ${data.status} | Risk: ${data.risk}. ${data.message}`;
        form.reset();
        loadHistory();
    } catch (error) {
        resultBox.textContent = "Could not connect to the server. Please try again.";
    }
});

async function loadHistory() {
    try {
        const response = await fetch("/api/transactions");
        const data = await response.json();
        historyBody.innerHTML = "";

        if (!data.transactions.length) {
            historyBody.innerHTML = '<tr><td colspan="6">No transactions yet.</td></tr>';
            return;
        }

        data.transactions.forEach((item) => {
            const row = document.createElement("tr");
            [item.id, item.sender, item.receiver,
             `₹${Number(item.amount).toFixed(2)}`, item.status, item.risk]
                .forEach((value) => {
                    const cell = document.createElement("td");
                    cell.textContent = value;
                    row.appendChild(cell);
                });
            historyBody.appendChild(row);
        });
    } catch (error) {
        historyBody.innerHTML = '<tr><td colspan="6">Could not load history.</td></tr>';
    }
}

document.getElementById("refresh-button").addEventListener("click", loadHistory);
loadHistory();
