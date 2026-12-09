// Site-owned preference: start in dark mode; respect every saved visitor choice.
try {
  if (!localStorage.getItem("theme")) {
    localStorage.setItem("theme", "dark");
    if (typeof setThemeSetting === "function") setThemeSetting("dark");
  }
} catch (_) { /* The existing theme handles browsers with restricted storage. */ }

// The installed search template HTML-escapes titles inside its JavaScript data.
// Decode the ampersand for the requested section label without changing the gem.
document.addEventListener("DOMContentLoaded", () => {
  customElements.whenDefined("ninja-keys").then(() => {
    const search = document.querySelector("ninja-keys");
    if (search && Array.isArray(search.data)) {
      search.data = search.data.map(item => ({ ...item, title: item.title.replace(/&amp;/g, "&") }));
    }
  });
}, { once: true });
