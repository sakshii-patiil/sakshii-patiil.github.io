// Turns the case file into a stepper with two decisions.
// case.html holds the whole case as a readable document. Every control is made
// here, so without JavaScript there are no dead buttons. Nothing is stored or sent.
(() => {
  const layout = document.querySelector(".case-layout");
  const stages = [...layout.querySelectorAll(".stage")];

  const element = (tag, className, ...children) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    node.append(...children);
    return node;
  };

  const button = (className, onClick, ...children) => {
    const node = element("button", className, ...children);
    node.type = "button";
    node.addEventListener("click", onClick);
    return node;
  };

  /* ---------- Decisions ---------- */

  // Builds a radio group from a .decision list and returns a function that resets it.
  const setUpDecision = (decision, index) => {
    const options = [...decision.querySelectorAll(".options > li")].map((item, position) => {
      const radio = element("input");
      radio.type = "radio";
      radio.name = `decision-${index}`;
      radio.id = `decision-${index}-${position}`;

      const name = item.querySelector(".option-name");
      const label = element("label", "option-name", ...name.childNodes);
      label.htmlFor = radio.id;
      name.replaceWith(label);
      item.prepend(radio);

      return { radio, result: item.querySelector(".option-result"), best: "best" in item.dataset };
    });

    const fieldset = element("fieldset", "", element("legend", "", decision.querySelector("h4")));
    fieldset.append(decision.querySelector(".options"));

    // One live region does two jobs: it shows the "choose first" message, and it
    // reads out results that sighted visitors see under their options.
    const status = element("p", "decision-status");
    status.setAttribute("role", "status");

    let timer;
    const announce = (message, { visible = false } = {}) => {
      status.classList.toggle("visually-hidden", !visible);
      status.textContent = "";
      // A short gap makes screen readers repeat a message that has not changed.
      clearTimeout(timer);
      timer = setTimeout(() => { status.textContent = message; }, 50);
    };

    // Stage 2 also has an outcome that names the best answer, so it waits for a result.
    const outcome = decision.parentElement.querySelector(".outcome");

    const showResults = (visibleOptions) => {
      options.forEach((option) => { option.result.hidden = !visibleOptions.includes(option); });
      if (outcome) outcome.hidden = !visibleOptions.length;
    };

    const clear = () => {
      showResults([]);
      clearTimeout(timer);
      status.textContent = "";
      status.classList.add("visually-hidden");
    };

    const check = () => {
      const chosen = options.find((option) => option.radio.checked);
      if (!chosen) {
        clear();
        announce("Choose an answer first.", { visible: true });
        return;
      }
      showResults([chosen]);
      announce(chosen.result.textContent);
    };

    const showAnswer = () => {
      showResults(options);
      const best = options.find((option) => option.best);
      announce(`All results are shown. ${best.result.textContent}`);
    };

    fieldset.addEventListener("change", clear);
    decision.append(
      fieldset,
      status,
      element("div", "actions",
        button("button", check, "Check my answer"),
        button("text-button", showAnswer, "Show the answer"))
    );
    clear();

    return () => {
      options.forEach((option) => { option.radio.checked = false; });
      clear();
    };
  };

  const resetDecisions = [...layout.querySelectorAll(".decision")].map(setUpDecision);

  /* ---------- Stage list ---------- */

  const stageButtons = stages.map((stage, index) => {
    const parts = [element("span", "", String(index + 1)), " ", element("span", "", stage.dataset.name)];
    if (stage.querySelector(".decision")) parts.push(" ", element("span", "decision-flag", "Decision"));
    return button("", () => goTo(index), ...parts);
  });

  const list = element("ol", "", ...stageButtons.map((stageButton) => element("li", "", stageButton)));
  list.id = "stage-list";

  // On small screens the list folds into this bar. CSS hides the bar on wide ones.
  const setListOpen = (open) => {
    bar.setAttribute("aria-expanded", open);
    list.classList.toggle("is-open", open);
  };
  const position = element("span");
  const bar = button("stage-bar", () => setListOpen(bar.getAttribute("aria-expanded") !== "true"),
    position, " ", element("span", "", "All stages"));
  bar.setAttribute("aria-controls", list.id);

  const startOver = button("text-button", () => {
    resetDecisions.forEach((reset) => reset());
    goTo(0);
  }, "Start over");

  const nav = element("nav", "stage-nav", bar, list, startOver);
  nav.setAttribute("aria-label", "Case stages");
  layout.prepend(nav);

  /* ---------- Moving between stages ---------- */

  stages.forEach((stage, index) => {
    stage.querySelector("h3").tabIndex = -1;

    const foot = element("div", "stage-foot");
    if (index > 0) foot.append(button("button secondary", () => goTo(index - 1), "Back"));
    if (index < stages.length - 1) {
      const nextName = element("span", "next-name", `: ${stages[index + 1].dataset.name}`);
      foot.append(button("button next", () => goTo(index + 1), "Next", nextName));
    }
    stage.append(foot);
  });

  const show = (current) => {
    stages.forEach((stage, index) => { stage.hidden = index !== current; });
    stageButtons.forEach((stageButton, index) => {
      if (index === current) stageButton.setAttribute("aria-current", "step");
      else stageButton.removeAttribute("aria-current");
    });
    position.textContent = `Stage ${current + 1} of ${stages.length}: ${stages[current].dataset.name}`;
    setListOpen(false);
  };

  const goTo = (index) => {
    show(index);
    const heading = stages[index].querySelector("h3");
    heading.focus({ preventScroll: true });

    // Stages differ in height, so the heading may now be off screen, or under the
    // header or the sample label below it.
    const { top, bottom } = heading.getBoundingClientRect();
    const covered = layout.closest(".case").querySelector(".sample-lead").getBoundingClientRect().bottom;
    if (top < covered || bottom > window.innerHeight) {
      layout.scrollIntoView({ behavior: "instant", block: "start" });
    }
  };

  layout.classList.add("is-stepper");
  show(0);
})();
