// Navegación activa, barra de progreso y visor de imágenes.
(() => {
  const links = [...document.querySelectorAll(".nav__list a")];
  const byId = new Map(links.map((a) => [a.hash.slice(1), a]));
  const bar = document.querySelector(".nav__progress span");

  const io = new IntersectionObserver(
    (entries) => {
      for (const e of entries) {
        if (!e.isIntersecting) continue;
        links.forEach((a) => a.classList.remove("is-active"));
        const a = byId.get(e.target.id);
        if (a) {
          a.classList.add("is-active");
          a.scrollIntoView({ block: "nearest", inline: "center", behavior: "smooth" });
        }
      }
    },
    { rootMargin: "-45% 0px -50% 0px" }
  );
  document.querySelectorAll("main > section").forEach((s) => io.observe(s));

  const onScroll = () => {
    const h = document.documentElement;
    const p = h.scrollTop / (h.scrollHeight - h.clientHeight || 1);
    bar.style.width = (p * 100).toFixed(2) + "%";
  };
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const dlg = document.querySelector(".lightbox");
  const big = dlg.querySelector("img");
  const cap = dlg.querySelector(".lightbox__cap");
  document.querySelectorAll(".zoom").forEach((btn) =>
    btn.addEventListener("click", () => {
      const img = btn.querySelector("img");
      big.src = img.src;
      big.alt = img.alt;
      cap.innerHTML = `<b>${img.alt}</b> — ` + btn.parentElement.querySelector("figcaption").innerHTML;
      dlg.showModal();
    })
  );
  dlg.querySelector(".lightbox__close").addEventListener("click", () => dlg.close());
  dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
})();
