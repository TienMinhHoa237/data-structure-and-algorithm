const languageSwitch = document.querySelector("[data-locale]");
const alternate = new URL(languageSwitch.href);

function updateLanguageLink() {
  alternate.search = window.location.search;
  alternate.hash = window.location.hash;
  languageSwitch.href = alternate.href;
}

updateLanguageLink();
window.addEventListener("hashchange", updateLanguageLink);

const filters = document.querySelector("[data-filters]");
if (filters) {
  const search = filters.querySelector("#search");
  const status = filters.querySelector("#status");
  const rows = [...document.querySelectorAll("[data-problem]")];
  const count = document.querySelector("[data-count]");
  const empty = document.querySelector("[data-empty]");
  const url = new URL(window.location.href);
  const initialStatus = url.searchParams.get("status");

  function normalize(text) {
    return text.toLowerCase().normalize("NFD").replace(/\p{Diacritic}/gu, "").replace(/đ/g, "d").trim();
  }

  const names = rows.map(row => normalize(
    row.dataset.search + " " + row.querySelector(".problem-name code").textContent
  ));
  search.value = url.searchParams.get("q") || "";
  if (initialStatus === "remaining" || initialStatus === "done") {
    status.value = initialStatus;
  }

  function applyFilters() {
    const query = normalize(search.value);
    let visible = 0;
    rows.forEach((row, index) => {
      const done = row.dataset.status === "done";
      const matches = status.value === "all" || done === (status.value === "done");
      row.hidden = !matches || !names[index].includes(query);
      if (!row.hidden) visible++;
    });
    count.textContent = count.dataset.count.replace("{count}", visible);
    empty.hidden = visible !== 0;
  }

  function updateFilters() {
    applyFilters();
    for (const [key, value] of [["q", search.value.trim()], ["status", status.value === "all" ? "" : status.value]]) {
      if (value) url.searchParams.set(key, value);
      else url.searchParams.delete(key);
    }
    url.hash = window.location.hash;
    window.history.replaceState(null, "", url);
    updateLanguageLink();
  }

  filters.hidden = false;
  filters.addEventListener("submit", event => {
    event.preventDefault();
    updateFilters();
  });
  search.addEventListener("input", updateFilters);
  status.addEventListener("change", updateFilters);
  applyFilters();
}
