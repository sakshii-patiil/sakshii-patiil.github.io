// Opens every <details> for printing, and puts the page back afterwards.
(() => {
  let closed = [];

  window.addEventListener("beforeprint", () => {
    closed.push(...document.querySelectorAll("main details:not([open])"));
    closed.forEach((details) => { details.open = true; });
  });

  window.addEventListener("afterprint", () => {
    closed.forEach((details) => { details.open = false; });
    closed = [];
  });
})();
