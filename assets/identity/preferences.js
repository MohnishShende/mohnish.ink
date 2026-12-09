// Site-owned preference: start in dark mode; respect every saved visitor choice.
try {
  if (!localStorage.getItem("theme")) {
    localStorage.setItem("theme", "dark");
    if (typeof setThemeSetting === "function") setThemeSetting("dark");
  }
} catch (_) { /* The existing theme handles browsers with restricted storage. */ }

document.addEventListener("DOMContentLoaded", () => {
  // 1. Decode single or repeated HTML ampersand escapes inside ninja-keys search items.
  if (window.customElements && typeof customElements.whenDefined === "function") {
    customElements.whenDefined("ninja-keys").then(() => {
      const search = document.querySelector("ninja-keys");
      if (search && Array.isArray(search.data)) {
        search.data = search.data.map(item => ({
          ...item,
          title: typeof item.title === "string" ? item.title.replace(/&(amp;)+/g, "&") : item.title,
          description: typeof item.description === "string" ? item.description.replace(/&(amp;)+/g, "&") : item.description,
        }));
      }
    });
  }

  // 2. Progressive-enhancement copy buttons for suggested citations, BibTeX and RIS.
  document.querySelectorAll("[data-copy-target]").forEach(btn => {
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-copy-target");
      const target = id ? document.getElementById(id) : null;
      if (!target || !navigator.clipboard) return;
      const original = btn.getAttribute("data-original-label") || btn.textContent;
      btn.setAttribute("data-original-label", original);
      try {
        await navigator.clipboard.writeText(target.textContent.trim());
        btn.textContent = "Copied";
        setTimeout(() => { btn.textContent = original; }, 1800);
      } catch (_) {
        btn.textContent = "Select text manually";
        setTimeout(() => { btn.textContent = original; }, 2200);
      }
    });
  });

  // 3. Progressive-enhancement filtering and sorting on section index pages.
  const toolbar = document.querySelector("[data-research-toolbar]");
  const grid = document.querySelector(".publication-grid");
  if (toolbar && grid) {
    const cards = Array.from(grid.querySelectorAll(".publication-card"));
    if (cards.length > 1) {
      toolbar.classList.add("is-ready");
      const countEl = document.querySelector("[data-index-count]");
      const emptyEl = document.querySelector("[data-filter-empty]");
      let activeStatus = "all";
      let activeTopic = "all";
      let activeSort = "chronological";

      const update = () => {
        const sorted = [...cards].sort((a, b) => {
          if (activeSort === "title") {
            return (a.dataset.title || "").localeCompare(b.dataset.title || "");
          }
          const da = a.dataset.sortDate || "";
          const db = b.dataset.sortDate || "";
          if (da !== db) return db.localeCompare(da);
          return (a.dataset.title || "").localeCompare(b.dataset.title || "");
        });
        let visible = 0;
        sorted.forEach(card => {
          grid.appendChild(card);
          const statusOk = activeStatus === "all" || card.dataset.statusGroup === activeStatus;
          const topics = (card.dataset.topics || "").split("|").filter(Boolean);
          const topicOk = activeTopic === "all" || topics.includes(activeTopic);
          const show = statusOk && topicOk;
          card.hidden = !show;
          if (show) visible += 1;
        });
        if (countEl) {
          const total = cards.length;
          const unit = total === 1 ? "text" : "texts";
          countEl.textContent = visible === total ? `${total} ${unit}` : `Showing ${visible} of ${total} ${unit}`;
        }
        if (emptyEl) emptyEl.classList.toggle("is-visible", visible === 0);
      };

      toolbar.querySelectorAll("[data-filter-status]").forEach(btn => {
        btn.addEventListener("click", () => {
          activeStatus = btn.getAttribute("data-filter-status") || "all";
          toolbar.querySelectorAll("[data-filter-status]").forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
          update();
        });
      });

      toolbar.querySelectorAll("[data-filter-topic]").forEach(btn => {
        btn.addEventListener("click", () => {
          activeTopic = btn.getAttribute("data-filter-topic") || "all";
          toolbar.querySelectorAll("[data-filter-topic]").forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
          update();
        });
      });

      toolbar.querySelectorAll("[data-sort-mode]").forEach(btn => {
        btn.addEventListener("click", () => {
          activeSort = btn.getAttribute("data-sort-mode") || "chronological";
          toolbar.querySelectorAll("[data-sort-mode]").forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
          update();
        });
      });
    }
  }
}, { once: true });
