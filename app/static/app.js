const form = document.querySelector("#calculator-form");
const firstNumber = document.querySelector("#first-number");
const secondNumber = document.querySelector("#second-number");
const result = document.querySelector("#result");

function showError(message) {
  result.textContent = `Ошибка: ${message}`;
  result.classList.add("error");
}

function showResult(value) {
  result.textContent = `Результат: ${value}`;
  result.classList.remove("error");
}

async function calculate(operation) {
  if (!form.reportValidity()) {
    return;
  }

  const payload = {
    a: Number(firstNumber.value),
    b: Number(secondNumber.value),
  };

  try {
    const response = await fetch(`/${operation}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(payload),
    });

    const data = await response.json();
    if (!response.ok) {
      showError(data.detail || "Не удалось выполнить вычисление");
      return;
    }

    showResult(data.result);
  } catch (error) {
    showError("Сервер недоступен");
  }
}

document.querySelectorAll("[data-operation]").forEach((button) => {
  button.addEventListener("click", () => {
    calculate(button.dataset.operation);
  });
});

form.addEventListener("submit", (event) => {
  event.preventDefault();
});
