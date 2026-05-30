document.addEventListener("DOMContentLoaded", () => {
  const display = document.getElementById("display");
  const errorEl = document.getElementById("error");
  const calcEl = document.getElementById("calculator");

  const buttons = [
    ["7","8","9","/"],
    ["4","5","6","*"],
    ["1","2","3","-"],
    ["0",".","⌫","+"],
    ["√","%","C","="],
  ];

  let current = "";
  let pendingOp = null;
  let pendingA = null;
  let justEvaluated = false;

  function renderButtons() {
    calcEl.innerHTML = "";
    for (const row of buttons) {
      for (const label of row) {
        const btn = document.createElement("button");
        btn.textContent = label;
        if (["+","-","*","/"].includes(label)) btn.classList.add("operator");
        if (label === "=") btn.classList.add("equals");
        if (label === "C") btn.classList.add("clear");
        btn.addEventListener("click", () => handleInput(label));
        calcEl.appendChild(btn);
      }
    }
  }

  function handleInput(label) {
    errorEl.textContent = "";

    if (label === "C") {
      current = ""; pendingOp = null; pendingA = null;
      justEvaluated = false; updateDisplay(""); return;
    }

    if (label === "⌫") {
      current = current.slice(0, -1);
      updateDisplay(current || "0"); return;
    }

    if (label === "√") {
      if (current === "") current = "0";
      callApi("sqrt", parseFloat(current), 0);
      justEvaluated = true; return;
    }

    if (label === "%") {
      if (current === "") current = "0";
      callApi("percentage", 100, parseFloat(current));
      justEvaluated = true; return;
    }

    if (["+","-","*","/"].includes(label)) {
      if (current === "" && pendingA === null) return;
      if (current === "") { pendingOp = label; return; }
      if (pendingA !== null) {
        doPending(parseFloat(current));
      }
      pendingA = parseFloat(current);
      pendingOp = label;
      current = "";
      justEvaluated = false; return;
    }

    if (label === "=") {
      if (pendingOp === null || current === "") return;
      doPending(parseFloat(current));
      justEvaluated = true; return;
    }

    // Digit or dot
    if (justEvaluated && label !== ".") { current = ""; justEvaluated = false; }
    if (label === "." && current.includes(".")) return;
    current += label;
    updateDisplay(current || "0");
  }

  function doPending(b) {
    if (!pendingOp || pendingA === null) return;
    const opMap = { "+": "add", "-": "subtract", "*": "multiply", "/": "divide" };
    callApi(opMap[pendingOp], pendingA, b);
    pendingOp = null; pendingA = null;
  }

  function callApi(operation, a, b) {
    fetch("/calculate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ operation, a, b }),
    })
      .then((r) => r.json())
      .then((data) => {
        if (data.error) { errorEl.textContent = data.error; return; }
        current = String(data.result);
        updateDisplay(current);
      })
      .catch(() => { errorEl.textContent = "Nettverksfeil"; });
  }

  function updateDisplay(val) {
    display.textContent = val || "0";
  }

  // Keyboard support
  document.addEventListener("keydown", (e) => {
    const key = e.key;
    if (/^[0-9.]$/.test(key)) handleInput(key);
    else if (["+","-","*","/"].includes(key)) handleInput(key);
    else if (key === "Enter" || key === "=") { e.preventDefault(); handleInput("="); }
    else if (key === "Backspace") { e.preventDefault(); handleInput("⌫"); }
    else if (key === "Escape") handleInput("C");
  });

  renderButtons();
  updateDisplay("0");
});
