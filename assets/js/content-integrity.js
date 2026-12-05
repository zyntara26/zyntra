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
      const metricSignals = ["revenue roas", "organic inq.", "ai bot resol.", "blended roas", "qualified leads", "acquisition cpa", "total profitable spend"];
      const metricCount = (text.match(/(?:\\$\\s?\\d[\\d,.]*|\\b\\d+(?:\\.\\d+)?\\s?(?:%|x|ms|seconds?|hours?|days?|leads|calls|clients|customers|meetings|projects)\\b)/gi) || []).length;
      const dashboardCopy = /dashboard|performance matrix|performance metrics|live metrics|client cohort|case stud(?:y|ies)|verified performance/i.test(text);
      if (metricSignals.filter(signal => text.includes(signal)).length >= 3 || dashboardCopy || (/(?:\\broas\\b|\\bcpa\\b|\\bkpi\\b|\\bmetrics\\b)/i.test(text) && metricCount >= 2)) section.remove();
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