/**
 * DGME 2027 — comportamiento del portal estático.
 *
 * Etapa 1: HTML, CSS y JavaScript en el navegador. No hay sesión ni API.
 *
 * Puntos de extensión hacia el LMS:
 * - ARQUITECTURA.modulos.lms            contenidos de 1.º a 9.º grado
 * - ARQUITECTURA.modulos.bibliotecaDigital  descargas institucionales
 * - ARQUITECTURA.modulos.almacen        inventario, entradas, salidas y reportes
 * - ARQUITECTURA.roles                  estudiante, docente, administrador
 * - data-action="descargar"             futuro enlace al repositorio
 * - data-grade                          futuro identificador de grado
 * - data-future-module                  futuro montaje de la vista
 *
 * Migración prevista del cliente: módulos TypeScript que consuman Node.js
 * y persistan catálogo, usuarios y movimientos en PostgreSQL.
 */
(function dgmePortal() {
  "use strict";

  var ARQUITECTURA = {
    version: "2027.1",
    etapa: "portal-estatico",
    pilaFutura: ["TypeScript", "Node.js", "PostgreSQL"],
    roles: ["estudiante", "docente", "administrador"],
    grados: [1, 2, 3, 4, 5, 6, 7, 8, 9],
    modulos: {
      lms: {
        estado: "planificado",
        audiencia: "jovenes-y-adultos",
        grados: [1, 2, 3, 4, 5, 6, 7, 8, 9]
      },
      bibliotecaDigital: {
        estado: "planificado",
        accionFutura: "descargar"
      },
      almacen: {
        estado: "planificado",
        funciones: [
          "inventario-textos",
          "entradas",
          "salidas",
          "distribucion-centros",
          "reportes",
          "estadisticas"
        ]
      },
      usuarios: {
        estado: "planificado",
        autenticacion: false
      }
    }
  };

  window.DGME = ARQUITECTURA;

  var root = document.documentElement;
  var body = document.body;
  var sidebar = document.querySelector("[data-sidebar]");
  var toggle = document.querySelector("[data-nav-toggle]");
  var backdrop = document.querySelector("[data-nav-backdrop]");
  var accordion = document.querySelector("[data-accordion]");
  var desktopQuery = window.matchMedia("(min-width: 980px)");

  root.classList.add("js");

  function setAccordion(open) {
    if (!accordion) {
      return;
    }
    var trigger = accordion.querySelector("[data-accordion-trigger]");
    var panel = accordion.querySelector(".nav-accordion__panel");
    accordion.classList.toggle("is-open", open);
    if (trigger) {
      trigger.setAttribute("aria-expanded", open ? "true" : "false");
    }
    if (panel) {
      if (open) {
        panel.removeAttribute("inert");
      } else {
        panel.setAttribute("inert", "");
      }
    }
  }

  function closeDrawer() {
    if (!sidebar || desktopQuery.matches) {
      return;
    }
    sidebar.classList.remove("is-open");
    if (toggle) {
      toggle.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
      toggle.setAttribute("aria-label", "Abrir menú");
    }
    if (backdrop) {
      backdrop.classList.remove("is-visible");
      backdrop.hidden = true;
    }
    body.style.overflow = "";
    sidebar.setAttribute("aria-hidden", "true");
  }

  function openDrawer() {
    if (!sidebar) {
      return;
    }
    sidebar.classList.add("is-open");
    if (toggle) {
      toggle.classList.add("is-open");
      toggle.setAttribute("aria-expanded", "true");
      toggle.setAttribute("aria-label", "Cerrar menú");
    }
    if (backdrop) {
      backdrop.hidden = false;
      window.requestAnimationFrame(function () {
        backdrop.classList.add("is-visible");
      });
    }
    body.style.overflow = "hidden";
    sidebar.setAttribute("aria-hidden", "false");
  }

  function syncDrawerToViewport() {
    if (!sidebar) {
      return;
    }
    if (desktopQuery.matches) {
      sidebar.classList.remove("is-open");
      sidebar.setAttribute("aria-hidden", "false");
      body.style.overflow = "";
      if (backdrop) {
        backdrop.classList.remove("is-visible");
        backdrop.hidden = true;
      }
      if (toggle) {
        toggle.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      }
      return;
    }
    if (!sidebar.classList.contains("is-open")) {
      sidebar.setAttribute("aria-hidden", "true");
    }
  }

  function markCurrentPage() {
    var page = body.getAttribute("data-page");
    if (!page) {
      return;
    }
    var links = document.querySelectorAll("[data-nav]");
    links.forEach(function (link) {
      var active = link.getAttribute("data-nav") === page;
      link.classList.toggle("is-active", active);
      if (active) {
        link.setAttribute("aria-current", "page");
        if (link.closest("[data-accordion]")) {
          setAccordion(true);
        }
      } else {
        link.removeAttribute("aria-current");
      }
    });
  }

  if (toggle && sidebar) {
    toggle.addEventListener("click", function () {
      if (sidebar.classList.contains("is-open")) {
        closeDrawer();
      } else {
        openDrawer();
      }
    });
  }

  if (backdrop) {
    backdrop.addEventListener("click", closeDrawer);
  }

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") {
      closeDrawer();
    }
  });

  if (sidebar) {
    sidebar.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        closeDrawer();
      }
    });
  }

  if (accordion) {
    var trigger = accordion.querySelector("[data-accordion-trigger]");
    if (trigger) {
      trigger.addEventListener("click", function () {
        setAccordion(!accordion.classList.contains("is-open"));
      });
    }
  }

  /**
   * Reserva para la biblioteca digital.
   * Cuando exista el repositorio, data-action="descargar" iniciará la descarga
   * del material indicado en data-resource, sin cambiar este punto de enganche.
   */
  document.addEventListener("click", function (event) {
    var action = event.target.closest("[data-action]");
    if (!action) {
      return;
    }
    if (action.getAttribute("data-action") === "descargar") {
      event.preventDefault();
    }
  });

  if (typeof desktopQuery.addEventListener === "function") {
    desktopQuery.addEventListener("change", syncDrawerToViewport);
  } else if (typeof desktopQuery.addListener === "function") {
    desktopQuery.addListener(syncDrawerToViewport);
  }

  markCurrentPage();
  syncDrawerToViewport();
  if (accordion) {
    setAccordion(accordion.classList.contains("is-open"));
  }
})();
