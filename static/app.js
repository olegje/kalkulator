document.addEventListener("DOMContentLoaded", () => {
  const display = document.getElementById("display");
  const errorEl = document.getElementById("error");
  const calcEl = document.getElementById("calculator");

  // Grid definition of calculator buttons
  const buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "⌫", "+"],
    ["√", "%", "C", "="],
  ];

  // Map symbols to accessible Norwegian aria-labels
  const buttonAriaLabels = {
    "⌫": "Slett siste siffer",
    "√": "Kvadratrot",
    "%": "Prosent",
    "C": "Nullstill alt",
    "=": "Er lik",
    "+": "Pluss",
    "-": "Minus",
    "*": "Gange",
    "/": "Dele"
  };

  let current = "";
  let pendingOp = null;
  let pendingA = null;
  let justEvaluated = false;

  // Generates and renders calculator buttons dynamically with aria attributes
  function renderButtons() {
    calcEl.innerHTML = "";
    for (const row of buttons) {
      for (const label of row) {
        const btn = document.createElement("button");
        btn.textContent = label;
        btn.setAttribute("type", "button");

        // Accessibility aria-label assignment
        const ariaLabel = buttonAriaLabels[label] || `Tall ${label}`;
        btn.setAttribute("aria-label", ariaLabel);

        // Styling classes
        if (["+", "-", "*", "/"].includes(label)) btn.classList.add("operator");
        if (label === "=") btn.classList.add("equals");
        if (label === "C") btn.classList.add("clear");

        btn.addEventListener("click", () => handleInput(label));
        calcEl.appendChild(btn);
      }
    }
  }

  // Handles digit entry, operator, and special command inputs
  function handleInput(label) {
    errorEl.textContent = "";

    if (label === "C") {
      current = "";
      pendingOp = null;
      pendingA = null;
      justEvaluated = false;
      updateDisplay("");
      return;
    }

    if (label === "⌫") {
      current = current.slice(0, -1);
      updateDisplay(current || "0");
      return;
    }

    if (label === "√") {
      if (current === "") current = "0";
      callApi("sqrt", parseFloat(current), 0);
      justEvaluated = true;
      return;
    }

    // Handles robust percentage logic for add/sub and mul/div modifiers
    if (label === "%") {
      if (current === "") current = "0";
      const val = parseFloat(current);
      if (pendingA !== null && ["+", "-"].includes(pendingOp)) {
        // Find percentage of the base (pendingA)
        callApi("percentage", pendingA, val);
      } else {
        // Default to dividing the current value by 100
        callApi("percentage", val, 1);
      }
      justEvaluated = true;
      return;
    }

    if (["+", "-", "*", "/"].includes(label)) {
      if (current === "" && pendingA === null) return;
      if (current === "") {
        pendingOp = label;
        return;
      }
      if (pendingA !== null) {
        doPending(parseFloat(current));
      }
      pendingA = parseFloat(current);
      pendingOp = label;
      current = "";
      justEvaluated = false;
      return;
    }

    if (label === "=") {
      if (pendingOp === null || current === "") return;
      doPending(parseFloat(current));
      justEvaluated = true;
      return;
    }

    // Handle digit and decimal dot insertion
    if (justEvaluated && label !== ".") {
      current = "";
      justEvaluated = false;
    }
    if (label === "." && current.includes(".")) return;
    current += label;
    updateDisplay(current || "0");
  }

  // Evaluates any pending binary operation
  function doPending(b) {
    if (!pendingOp || pendingA === null) return;
    const opMap = { "+": "add", "-": "subtract", "*": "multiply", "/": "divide" };
    callApi(opMap[pendingOp], pendingA, b);
    pendingOp = null;
    pendingA = null;
  }

  // Calls the backend calculate JSON API endpoint
  function callApi(operation, a, b) {
    fetch("/calculate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ operation, a, b }),
    })
      .then((r) => r.json())
      .then((data) => {
        if (data.error) {
          errorEl.textContent = data.error;
          return;
        }
        current = String(data.result);
        updateDisplay(current);
      })
      .catch(() => {
        errorEl.textContent = "Nettverksfeil";
      });
  }

  // Safely updates the display element
  function updateDisplay(val) {
    display.textContent = val || "0";
  }

  // Keyboard support mapping physical keys to calculator inputs
  document.addEventListener("keydown", (e) => {
    const key = e.key;
    if (/^[0-9.]$/.test(key)) {
      handleInput(key);
    } else if (["+", "-", "*", "/"].includes(key)) {
      handleInput(key);
    } else if (key === "Enter" || key === "=") {
      // Only intercept Enter if focus is NOT on a calculator button,
      // so keyboard users can activate buttons normally (UU).
      if (!document.activeElement || !calcEl.contains(document.activeElement)) {
        e.preventDefault();
        handleInput("=");
      }
    } else if (key === "Backspace") {
      e.preventDefault();
      handleInput("⌫");
    } else if (key === "Escape") {
      handleInput("C");
    } else if (key === "%") {
      handleInput("%");
    } else if (key === "r" || key === "q") {
      handleInput("√");
    }
  });

  renderButtons();
  updateDisplay("0");
});
