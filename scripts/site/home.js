const key = "platforms-lab-lang";
let lang = "en";
try { lang = localStorage.getItem(key) === "tr" ? "tr" : "en"; } catch (e) {}

function loadFrame(dialog) {
  const frame = dialog.querySelector("section:not([hidden]) iframe");
  if (!frame) return;
  const src = frame.dataset.src + "?window=" + lang;
  if (frame.getAttribute("src") !== src) frame.setAttribute("src", src);
}

function setLang(next) {
  lang = next;
  document.documentElement.lang = lang;
  document.querySelectorAll(".en").forEach((el) => { el.hidden = lang !== "en"; });
  document.querySelectorAll(".tr").forEach((el) => { el.hidden = lang !== "tr"; });
  document.querySelectorAll("button[data-set]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.set === lang)));
  try { localStorage.setItem(key, lang); } catch (e) {}
}

function open(id) {
  const dialog = document.getElementById(id);
  if (!dialog || dialog.tagName !== "DIALOG" || dialog.open) return;
  dialog.showModal();
  loadFrame(dialog);
}

document.addEventListener("click", (event) => {
  const set = event.target.closest("[data-set]");
  if (set) { setLang(set.dataset.set); return; }
  const app = event.target.closest("[data-open]");
  if (app) { open(app.dataset.open); return; }
  const dialog = event.target.closest("dialog");
  if (!dialog) return;
  if (event.target === dialog) { dialog.close(); return; }
  const tab = event.target.closest("aside > [data-pane]");
  if (!tab) return;
  dialog.querySelectorAll("aside > [data-pane]").forEach((b) => b.classList.toggle("on", b === tab));
  dialog.querySelectorAll("section").forEach((s) => { s.hidden = s.dataset.pane !== tab.dataset.pane; });
  dialog.querySelectorAll("h2 > span").forEach((s) => { s.style.display = s.dataset.pane === tab.dataset.pane ? "" : "none"; });
  loadFrame(dialog);
});

setLang(lang);
open(location.hash.slice(1));
addEventListener("hashchange", () => open(location.hash.slice(1)));
