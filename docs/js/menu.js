// The menu on small and medium screens is a <details> element, so it opens without this file.
// This closes it when a link is chosen, when focus leaves it, and on Escape.
(() => {
  const menu = document.querySelector(".menu");
  const summary = menu.querySelector("summary");

  menu.addEventListener("click", (event) => {
    if (event.target.closest("a")) menu.open = false;
  });

  menu.addEventListener("focusout", (event) => {
    if (event.relatedTarget && !menu.contains(event.relatedTarget)) menu.open = false;
  });

  menu.addEventListener("keydown", (event) => {
    if (event.key !== "Escape" || !menu.open) return;
    menu.open = false;
    summary.focus();
  });
})();
