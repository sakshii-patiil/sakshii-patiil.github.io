// How I did it, on the See me work page. The HTML shows every part. This shows one at a time,
// whatever their number. The address decides which one, so links, reload and the browser's
// Back button work.
(() => {
  const parts = [...document.querySelectorAll(".part")];
  const list = document.querySelector(".part-list");
  const links = [...list.querySelectorAll("a")];
  const picker = list.querySelector("details");
  const wide = window.matchMedia("(min-width: 1024px)");

  const showPart = (part) => {
    const number = parts.indexOf(part) + 1;
    parts.forEach((other) => { other.hidden = other !== part; });
    links.forEach((link) => {
      if (link.hash === `#${part.id}`) link.setAttribute("aria-current", "step");
      else link.removeAttribute("aria-current");
    });
    list.querySelector(".part-now").textContent = `Part ${number} of ${parts.length}`;
    picker.open = wide.matches;
  };

  const followAddress = () => {
    if (!location.hash) {
      showPart(parts[0]);
      return;
    }
    const target = document.getElementById(location.hash.slice(1));
    const part = target?.closest(".part");
    if (part) showPart(part);
    target?.scrollIntoView();
    if (part && target === part) part.querySelector("h3").focus({ preventScroll: true });
  };

  document.querySelectorAll(".part-foot .buttons").forEach((buttons) => { buttons.hidden = false; });
  showPart(parts[0]);
  followAddress();
  // The browser goes to the address once more while the page loads, and drops the focus.
  // After a quick reload WebKit also returns to the top just after loading, so go there again.
  window.addEventListener("load", () => {
    if (!location.hash) return;
    followAddress();
    setTimeout(followAddress);
  });

  window.addEventListener("hashchange", followAddress);
  wide.addEventListener("change", () => { picker.open = wide.matches; });

  // A link to the address already shown does not fire hashchange.
  document.addEventListener("click", (event) => {
    const link = event.target.closest('a[href^="#part-"]');
    if (!link || link.hash !== location.hash) return;
    event.preventDefault();
    followAddress();
  });
})();
