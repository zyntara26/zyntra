/* Zyntara content integrity and accessible navigation. */
(() => {
  const phrases = [
    "results that speak",
    "what growth leaders say",
    "client testimonials",
    "authentic testimonials",
    "partner reputation",
    "verified performance",
    "zyntara performance matrix"
  ];

  const metricPattern = /(?:\$\s?\d[\d,.]*|[<>+]?\s?\d+(?:\.\d+)?\s?(?:%|x|ms|seconds?|hours?|days?|\/7|leads|calls|clients|customers|meetings|projects|clicks|rank|s)\b)/gi;

  const removeUnsupportedProof = () => {
    document.querySelectorAll("section").forEach(section => {
      const headings = [...section.querySelectorAll("h1,h2,h3")].map(node => node.textContent.trim().toLowerCase());
      if (headings.some(text => phrases.some(phrase => text.includes(phrase)))) {
        section.remove();
        return;
      }

      const text = (section.innerText || "").toLowerCase();
      const markup = section.innerHTML.toLowerCase();
      const metricSignals = ["revenue roas", "organic inq.", "ai bot resol.", "blended roas", "qualified leads", "acquisition cpa", "total profitable spend"];
      const metricCount = (text.match(metricPattern) || []).length;
      const dashboardCopy = /case stud(?:y|ies)|verified performance/i.test(text);
      if (metricSignals.filter(signal => text.includes(signal)).length >= 3 || dashboardCopy) {
        section.remove();
        return;
      }

      const mockup = [...section.querySelectorAll("div")].reverse().find(block =>
        /zyntara performance matrix|google search console|zyntara_os \/\/ core graph|live growth performance/i.test(block.innerText || "")
      );
      if (mockup) {
        let panel = mockup;
        while (panel.parentElement && panel.parentElement !== section &&
               !/rounded-(?:2xl|3xl)/.test(panel.className || "")) panel = panel.parentElement;
        panel.remove();
      }

      [...section.querySelectorAll("div")].reverse().forEach(block => {
        if (!block.isConnected) return;
        const blockText = (block.innerText || "").toLowerCase();
        const count = (blockText.match(metricPattern) || []).length;
        const proofLabels = /average|avg\b|roas|cpa|cpl|organic clicks|rank lift|lead lift|growth verticals|client impact|ip ownership|profitable spend|mobile fluid|sub-second loads/i.test(blockText);
        if (count >= 3 && proofLabels) block.remove();
      });

      if (/(?:\broas\b|\bcpa\b|\bcpl\b|\bkpi\b|\bmetrics\b|trust badges|proof badges|trust metrics)/i.test(markup) && metricCount >= 2) {
        const grids = [...section.querySelectorAll("div")].reverse();
        const proofGrid = grids.find(block => {
          const t = (block.innerText || "").toLowerCase();
          return (t.match(metricPattern) || []).length >= 3 &&
            /average|avg\b|roas|cpa|cpl|clicks|rank lift|lead lift|growth verticals|client impact|profitable spend|mobile fluid/i.test(t);
        });
        if (proofGrid) proofGrid.remove();
      }
    });

    const liveEngine = [...document.querySelectorAll("body *")].find(node =>
      node.children.length === 0 && (node.textContent || "").trim().toLowerCase() === "zyntara live engine"
    );
    if (liveEngine) {
      let node = liveEngine.parentElement;
      while (node && node !== document.body) {
        if (node.matches("div.relative.rounded-2xl")) { node.remove(); break; }
        node = node.parentElement;
      }
    }

    // Remove any visible platform-style AI attribution if present in the page markup.
    [...document.querySelectorAll("body *")].reverse().forEach(node => {
      if (node.children.length === 0 && /made with ai/i.test(node.textContent || "")) {
        const badge = node.closest("a,small,span,div");
        if (badge && badge !== document.body) badge.remove();
      }
    });
  };

  const setupNavigation = () => {
    const toggle = document.getElementById("mobile-menu-toggle");
    const drawer = document.getElementById("mobile-nav-drawer");
    if (toggle && drawer) {
      toggle.textContent = "Menu";
      toggle.setAttribute("aria-expanded", "false");
      toggle.addEventListener("click", () => {
        const isOpen = drawer.classList.toggle("hidden") === false;
        toggle.textContent = isOpen ? "Close" : "Menu";
        toggle.setAttribute("aria-expanded", String(isOpen));
      });
      drawer.querySelectorAll("a").forEach(link => link.addEventListener("click", () => {
        drawer.classList.add("hidden");
        toggle.textContent = "Menu";
        toggle.setAttribute("aria-expanded", "false");
      }));
    }

    const servicesToggle = document.getElementById("mobile-services-toggle");
    const servicesList = document.getElementById("mobile-services-list");
    if (servicesToggle && servicesList) {
      servicesToggle.setAttribute("role", "button");
      servicesToggle.setAttribute("tabindex", "0");
      const flip = () => {
        const open = servicesList.classList.toggle("hidden") === false;
        servicesToggle.setAttribute("aria-expanded", String(open));
      };
      servicesToggle.addEventListener("click", flip);
      servicesToggle.addEventListener("keydown", event => {
        if (event.key === "Enter" || event.key === " ") { event.preventDefault(); flip(); }
      });
    }
  };

  const setupFaqs = () => {
    document.querySelectorAll(".faq-toggle,[data-faq-toggle]").forEach(button => {
      button.addEventListener("click", () => {
        const item = button.closest(".faq-item") || button.parentElement;
        const content = item.querySelector(".faq-content,[data-faq-content]") || item.nextElementSibling;
        if (!content) return;
        const willOpen = content.classList.contains("hidden");
        const parent = item.closest(".faq-container") || item.parentElement;
        if (parent) parent.querySelectorAll(".faq-content,[data-faq-content]").forEach(node => node.classList.add("hidden"));
        if (willOpen) content.classList.remove("hidden");
        button.setAttribute("aria-expanded", String(willOpen));
      });
    });
  };

  const preventFalseFormSuccess = () => {
    document.querySelectorAll("form").forEach(form => {
      form.addEventListener("submit", event => {
        event.preventDefault();
        let status = form.querySelector(".form-status");
        if (!status) {
          status = document.createElement("p");
          status.className = "form-status";
          status.setAttribute("role", "status");
          status.style.cssText = "margin-top:12px;padding:12px;border:1px solid #dfe4ea;background:#fff;color:#17202d;border-radius:4px";
          form.appendChild(status);
        }
        status.textContent = "This form is not connected yet. Please use the contact details shown on this page.";
      });
    });
  };

  const init = () => {
    removeUnsupportedProof();
    setupNavigation();
    setupFaqs();
    preventFalseFormSuccess();
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init, { once: true });
  else init();
})();