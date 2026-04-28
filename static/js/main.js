const header = document.querySelector("[data-header]");
const nav = document.querySelector("[data-nav]");
const navToggle = document.querySelector("[data-nav-toggle]");

function closeNav() {
  if (!nav) return;
  nav.classList.remove("is-open");
  navToggle?.setAttribute("aria-label", "Открыть меню");
}

function toggleNav() {
  if (!nav) return;
  nav.classList.toggle("is-open");
  navToggle?.setAttribute("aria-label", nav.classList.contains("is-open") ? "Закрыть меню" : "Открыть меню");
}

navToggle?.addEventListener("click", () => toggleNav());

document.addEventListener("click", (e) => {
  const t = e.target;
  if (!(t instanceof HTMLElement)) return;
  if (!nav?.classList.contains("is-open")) return;
  if (t.closest("[data-nav]") || t.closest("[data-nav-toggle]")) return;
  closeNav();
});

document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") closeNav();
});

document.querySelectorAll('a[href^="#"]').forEach((a) => {
  a.addEventListener("click", () => closeNav());
});

const leadForm = document.querySelector("[data-lead-form]");
leadForm?.addEventListener("submit", (e) => {
  e.preventDefault();

  const form = e.currentTarget;
  if (!(form instanceof HTMLFormElement)) return;

  const fd = new FormData(form);
  const name = String(fd.get("name") || "").trim();
  const phone = String(fd.get("phone") || "").trim();
  const topic = String(fd.get("topic") || "").trim();

  if (!phone) {
    const phoneInput = form.querySelector('input[name="phone"]');
    phoneInput?.focus();
    return;
  }

  const msgLines = [
    "Здравствуйте! Хочу расчёт.",
    topic ? `Тема: ${topic}` : null,
    name ? `Имя: ${name}` : null,
    phone ? `Телефон: ${phone}` : null,
  ].filter(Boolean);

  const text = encodeURIComponent(msgLines.join("\n"));
  const wa = `https://wa.me/77021653434?text=${text}`;
  window.open(wa, "_blank", "noreferrer");

  const ok = form.querySelector("[data-form-ok]");
  if (ok instanceof HTMLElement) ok.hidden = false;
});

