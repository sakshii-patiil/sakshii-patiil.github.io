// Shows the whole of an item that gets keyboard focus. Firefox does not scroll when the
// item is already partly in view, so the window edge or the sticky label could cut it.
// Mouse focus is left alone: a scroll in the middle of a click would move the target.
(() => {
  document.addEventListener("focusin", ({ target }) => {
    if (!target.matches("a, button, summary, pre") || !target.matches(":focus-visible")) return;

    if (target.offsetHeight < window.innerHeight * 0.75) target.scrollIntoView({ block: "nearest" });
  });
})();
