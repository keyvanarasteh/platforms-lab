const key = "platforms-lab-lang";
let lang = "en";
try { lang = localStorage.getItem(key) === "tr" ? "tr" : "en"; } catch (e) {}

let supportsDisplayTransition;
function canTransitionDisplay() {
  if (supportsDisplayTransition !== undefined) return supportsDisplayTransition;
  if (!window.CSS?.supports?.("transition-behavior", "allow-discrete") || !document.body) {
    return false;
  }
  const probe = document.createElement("div");
  probe.style.cssText = "transition: display 1s allow-discrete !important; display: block;";
  document.body.appendChild(probe);
  getComputedStyle(probe).display;
  probe.style.display = "none";
  supportsDisplayTransition = getComputedStyle(probe).display === "block";
  probe.remove();
  return supportsDisplayTransition;
}

function supportsTopLayerExit() {
  return window.CSS?.supports?.("overlay", "auto") && canTransitionDisplay();
}

async function closeDialog(dialog) {
  if (!dialog.open || dialog.hasAttribute("data-closing")) return;
  if (!supportsTopLayerExit()) {
    dialog.setAttribute("data-closing", "");
    const animations = dialog.getAnimations({ subtree: true });
    if (animations.length > 0) {
      await Promise.race([
        Promise.allSettled(animations.map((a) => a.finished)),
        new Promise((r) => setTimeout(r, 400)),
      ]);
    }
    if (!dialog.hasAttribute("data-closing")) return;
    dialog.removeAttribute("data-closing");
  }
  dialog.close();
}

function loadFrame(dialog) {
  const frame = dialog.querySelector("section:not([hidden]) iframe[data-src]");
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

// Only the video on screen is loaded, so switching chapter or closing stops playback.
function syncVideos() {
  document.querySelectorAll("iframe[data-video]").forEach((frame) => {
    const shown = frame.closest("dialog").open && !frame.closest("section").hidden;
    if (!shown) frame.removeAttribute("src");
    else if (!frame.getAttribute("src")) frame.setAttribute("src", frame.dataset.video);
  });
}

function showPane(dialog, pane) {
  dialog.querySelectorAll("aside > [data-pane]").forEach((b) => b.classList.toggle("on", b.dataset.pane === pane));
  dialog.querySelectorAll("section").forEach((s) => { s.hidden = s.dataset.pane !== pane; });
  dialog.querySelectorAll("h2 > span").forEach((s) => { s.style.display = s.dataset.pane === pane ? "" : "none"; });
  loadFrame(dialog);
  syncVideos();
}

function open(id) {
  const dialog = document.getElementById(id);
  if (!dialog || dialog.tagName !== "DIALOG") return;
  dialog.removeAttribute("data-closing");
  if (!dialog.open) dialog.showModal();
  loadFrame(dialog);
  syncVideos();
}

document.addEventListener("click", (event) => {
  const set = event.target.closest("[data-set]");
  if (set) { setLang(set.dataset.set); return; }
  const app = event.target.closest("[data-open]");
  if (app) { open(app.dataset.open); return; }
  const guide = event.target.closest("[data-guide]");
  if (guide) {
    guide.closest("dialog").close();
    open("guide");
    showPane(document.getElementById("guide"), guide.dataset.guide);
    return;
  }
  const dialog = event.target.closest("dialog");
  if (!dialog) return;
  if (event.target === dialog) { closeDialog(dialog); return; }
  const tab = event.target.closest("aside > [data-pane]");
  if (!tab) return;
  showPane(dialog, tab.dataset.pane);
});

document.addEventListener("close", syncVideos, true);

document.addEventListener("cancel", (event) => {
  if (event.target.tagName === "DIALOG") {
    event.preventDefault();
    closeDialog(event.target);
  }
}, true);

document.addEventListener("submit", (event) => {
  const form = event.target;
  if (form.getAttribute("method") !== "dialog") return;
  const dialog = form.closest("dialog");
  if (dialog) {
    event.preventDefault();
    closeDialog(dialog);
  }
});

setLang(lang);
open(location.hash.slice(1));
addEventListener("hashchange", () => open(location.hash.slice(1)));
