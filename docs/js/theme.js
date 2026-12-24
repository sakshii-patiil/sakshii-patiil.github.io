// Light and dark theme.
// With no stored choice, CSS follows the system setting. A click on the toggle
// stores a choice, which this file applies as data-theme on <html>.
// Loaded in <head> without "defer", so a stored choice is set before first paint.
(() => {
  const KEY = "theme";
  const COLORS = { light: "#ffffff", dark: "#15152e" };
  const root = document.documentElement;
  const system = window.matchMedia("(prefers-color-scheme: dark)");

  // Storage can be blocked. The toggle then still works, but only until reload.
  const readChoice = () => {
    try {
      const value = localStorage.getItem(KEY);
      return value in COLORS ? value : null;
    } catch {
      return null;
    }
  };

  const storeChoice = (theme) => {
    try {
      localStorage.setItem(KEY, theme);
    } catch {
      // Nothing to do: the choice lasts for this page view.
    }
  };

  const currentTheme = () => root.dataset.theme ?? (system.matches ? "dark" : "light");

  const applyChoice = (theme) => {
    root.dataset.theme = theme;
    document.querySelectorAll('meta[name="theme-color"]').forEach((meta) => {
      meta.content = COLORS[theme];
    });
  };

  const choice = readChoice();
  if (choice) applyChoice(choice);

  document.addEventListener("DOMContentLoaded", () => {
    const toggle = document.querySelector(".theme-toggle");
    const showState = () => toggle.setAttribute("aria-pressed", currentTheme() === "dark");

    toggle.addEventListener("click", () => {
      const next = currentTheme() === "dark" ? "light" : "dark";
      applyChoice(next);
      storeChoice(next);
      showState();
    });
    system.addEventListener("change", showState);

    showState();
    toggle.hidden = false;
  });
})();
