const screen = document.getElementById("screen");

function append(value) {
    screen.value += value;
}

function clearScreen() {
    screen.value = "";
}

function deleteLast() {
    screen.value = screen.value.slice(0, -1);
}

async function calculate() {
    const expression = screen.value;

    try {
        const response = await fetch("/calculate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ expression: expression })
        });

        const data = await response.json();

        if (data.result !== undefined) {
            screen.value = data.result;
        } else {
            screen.value = "Error";
        }
    } catch (error) {
        screen.value = "Error";
    }
}
