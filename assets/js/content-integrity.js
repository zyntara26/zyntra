/* Zyntara content integrity: remove unverified proof and simulated success UI. */
(() => {
  const phrases = [
    "results that speak",
    "what growth leaders say",
    "client testimonials",
    "authentic testimonials",
    "partner reputation",
    "live growth performance",
    "verified performance",
    "zyntara performance matrix"
  ];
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
      const metricPattern = /(?:\$\s?\d[\d,.]*|[<>+]?\s?\d+(?:\.\d+)?\s?(?:%|x|ms|seconds?|hours?|days?|\/7|leads|calls|clients|customers|meetings|projects|clicks|rank|s)\b)/gi;
      const metricCount = (text.match(metricPattern) || []).length;
      const dashboardCopy = /case stud(?:y|ies)|verified performance/i.test(text);
      if (metricSignals.filter(signal => text.includes(signal)).length >= 3 || dashboardCopy) {
        section.remove();
        return;
      }
      // Remove interface mockups that present invented live telemetry.
      const mockup = [...section.querySelectorAll("div")].reverse().find(block =>
        /zyntara performance matrix|google search console|zyntara_os \/\/ core graph|live growth performance/i.test(block.innerText || "")
      );
      if (mockup) {
        let panel = mockup;
        while (panel.parentElement && panel.parentElement !== section &&
               !/rounded-(?:2xl|3xl)/.test(panel.className || "")) panel = panel.parentElement;
        panel.remove();
      }
      // Remove standalone proof-stat grids from otherwise useful hero sections.
      [...section.querySelectorAll("div")].reverse().forEach(block => {
        if (!block.isConnected) return;
        const blockText = (block.innerText || "").toLowerCase();
        const count = (blockText.match(metricPattern) || []).length;
        const proofLabels = /average|avg\b|roas|cpa|cpl|organic clicks|rank lift|lead lift|growth verticals|client impact|ip ownership|profitable spend|mobile fluid|sub-second loads/i.test(blockText);
        if (count >= 3 && proofLabels) block.remove();
      });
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
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", removeUnsupportedProof, { once: true });
  else removeUnsupportedProof();
})();