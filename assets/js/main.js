/* Ronel Flamengco — portfolio interactions */
(function () {
  "use strict";

  var root = document.documentElement;
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Header shadow ---------- */
  var header = document.querySelector(".site-header");
  function onScroll() {
    if (!header) return;
    if (window.scrollY > 8) {
      header.classList.add("is-scrolled");
    } else {
      header.classList.remove("is-scrolled");
    }
  }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* ---------- Mobile navigation ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var menu = document.getElementById("mobile-menu");
  if (toggle && menu) {
    var setNav = function (open) {
      document.body.classList.toggle("nav-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      if (open) {
        var first = menu.querySelector("a");
        if (first) first.focus();
      } else {
        toggle.focus();
      }
    };

    toggle.addEventListener("click", function () {
      setNav(!document.body.classList.contains("nav-open"));
    });

    menu.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        document.body.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && document.body.classList.contains("nav-open")) {
        document.body.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth > 760 && document.body.classList.contains("nav-open")) {
        document.body.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* ---------- Scroll reveal ---------- */
  var reveals = document.querySelectorAll(".reveal");
  if (reveals.length) {
    if (reduceMotion || !("IntersectionObserver" in window)) {
      reveals.forEach(function (el) { el.classList.add("is-visible"); });
    } else {
      // stagger siblings that share a reveal group
      reveals.forEach(function (el, i) {
        var siblings = el.parentElement ? el.parentElement.querySelectorAll(".reveal") : [];
        var position = 0;
        if (el.parentElement) {
          el.parentElement.querySelectorAll(".reveal").forEach(function (s, j) {
            if (s === el) position = j;
          });
        }
        el.style.setProperty("--d", (position % 6) * 70 + "ms");
      });
      var observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
      reveals.forEach(function (el) { observer.observe(el); });
    }
  }

  /* ---------- Portfolio filters + detail dialog ---------- */
  var filterBar = document.querySelector("[data-filters]");
  var projectsGrid = document.getElementById("projects-grid");
  var dialog = document.getElementById("project-dialog");
  var dataEl = document.getElementById("project-data");

  if (filterBar && projectsGrid) {
    var cards = Array.prototype.slice.call(projectsGrid.querySelectorAll(".project"));
    var status = document.getElementById("filter-status");
    var data = {};
    if (dataEl) {
      try { data = JSON.parse(dataEl.textContent); } catch (err) { data = {}; }
    }

    filterBar.querySelectorAll("[data-filter]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var filter = btn.getAttribute("data-filter");
        filterBar.querySelectorAll("[data-filter]").forEach(function (b) {
          b.setAttribute("aria-pressed", String(b === btn));
        });
        var shown = 0;
        cards.forEach(function (card) {
          var match = filter === "all" || card.getAttribute("data-category") === filter;
          card.hidden = !match;
          if (match) shown++;
        });
        if (status) status.textContent = "Showing " + shown + " practice project" + (shown === 1 ? "" : "s") + ".";
      });
    });
  }

  if (dialog && dataEl) {
    var dialogCard = document.querySelector(".dialog__card");
    var dialogBody = document.getElementById("dialog-body");
    var dialogData = {};
    try { dialogData = JSON.parse(dataEl.textContent); } catch (err) { dialogData = {}; }

    function buildProject(slug) {
      var p = dialogData[slug];
      if (!p) return;
      dialogBody.innerHTML = "";

      var badges = document.createElement("div");
      badges.className = "dialog__badges";
      [p.category_label || p.category, "Practice project"].forEach(function (label) {
        var s = document.createElement("span");
        s.className = "pill" + (label === "Practice project" ? " pill--muted" : "");
        s.textContent = label;
        badges.appendChild(s);
      });
      dialogBody.appendChild(badges);

      var grid = document.createElement("div");
      grid.className = "dialog__grid";

      var heading = document.createElement("h2");
      heading.textContent = p.title;
      dialogBody.appendChild(heading);

      var preview = document.createElement("div");
      preview.className = "dialog__preview";
      var previewImg = document.createElement("img");
      previewImg.src = "assets/img/portfolio/" + p.image;
      previewImg.alt = p.title + " — project preview";
      preview.appendChild(previewImg);
      dialogBody.appendChild(preview);

      var left = document.createElement("div");
      left.className = "dialog__block";
      var hPurpose = document.createElement("h3");
      hPurpose.textContent = "Purpose";
      var pPurpose = document.createElement("p");
      pPurpose.textContent = p.purpose;
      left.appendChild(hPurpose);
      left.appendChild(pPurpose);

      var hDesc = document.createElement("h3");
      hDesc.textContent = "What it includes";
      var pDesc = document.createElement("p");
      pDesc.style.marginTop = "22px";
      pDesc.textContent = p.description;
      left.appendChild(hDesc);
      left.appendChild(pDesc);

      var hNote = document.createElement("h3");
      hNote.textContent = "About this project";
      var pNote = document.createElement("p");
      pNote.style.marginTop = "22px";
      pNote.textContent = p.note;
      left.appendChild(hNote);
      left.appendChild(pNote);
      grid.appendChild(left);

      var right = document.createElement("div");
      right.className = "dialog__block";
      var hTools = document.createElement("h3");
      hTools.textContent = "Tools used";
      var tools = document.createElement("div");
      tools.className = "dialog__tools";
      p.tools.forEach(function (t) {
        var tag = document.createElement("span");
        tag.className = "tag";
        tag.textContent = t;
        tools.appendChild(tag);
      });
      right.appendChild(hTools);
      right.appendChild(tools);

      var hSkills = document.createElement("h3");
      hSkills.textContent = "Skills demonstrated";
      var skills = document.createElement("ul");
      p.skills.forEach(function (s) {
        var li = document.createElement("li");
        li.textContent = s;
        skills.appendChild(li);
      });
      right.appendChild(hSkills);
      right.appendChild(skills);
      grid.appendChild(right);
      dialogBody.appendChild(grid);

      var note = document.createElement("div");
      note.className = "dialog__note";
      note.textContent = "This is a practice project, not client work. Replace the preview and details with your own project files, screenshots and links before publication.";
      dialogBody.appendChild(note);

      var actions = document.createElement("div");
      actions.className = "dialog__actions";
      var mail = document.createElement("a");
      mail.className = "btn btn--charcoal btn--sm";
      mail.href = "mailto:ronel.flamengco.va@gmail.com?subject=" + encodeURIComponent("Project walkthrough: " + p.title);
      mail.textContent = "Request a walkthrough";
      actions.appendChild(mail);
      var back = document.createElement("button");
      back.type = "button";
      back.className = "btn btn--ghost btn--sm";
      back.textContent = "Keep browsing";
      back.addEventListener("click", function () { dialog.close(); });
      actions.appendChild(back);
      dialogBody.appendChild(actions);
    }

    function openProject(slug) {
      buildProject(slug);
      if (typeof dialog.showModal === "function") {
        dialog.showModal();
      } else {
        dialog.setAttribute("open", "");
      }
      document.body.style.overflow = "hidden";
    }

    function closeProject() {
      dialog.close();
      document.body.style.overflow = "";
    }

    document.querySelectorAll("[data-project-open]").forEach(function (trigger) {
      trigger.addEventListener("click", function (e) {
        // Let the card click handler handle non-button areas; buttons open directly.
        e.preventDefault();
        openProject(trigger.getAttribute("data-project-open"));
      });
    });

    var closeBtn = dialog.querySelector(".dialog__close");
    if (closeBtn) closeBtn.addEventListener("click", closeProject);

    dialog.addEventListener("close", function () {
      document.body.style.overflow = "";
    });

    dialog.addEventListener("click", function (e) {
      if (e.target === dialog) closeProject();
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && dialog.open) {
        e.preventDefault();
        closeProject();
      }
    });

    // Card click (the CTA button is also handled above; guard double-fires)
    projectsGrid.querySelectorAll(".project").forEach(function (card) {
      card.addEventListener("click", function (e) {
        if (e.target.closest("a, button")) return;
        openProject(card.getAttribute("data-project"));
      });
      card.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          openProject(card.getAttribute("data-project"));
        }
      });
    });

    // Make each card keyboard reachable via its CTA button only (card itself is not focusable).
    projectsGrid.querySelectorAll(".project__cta").forEach(function (cta) {
      cta.addEventListener("click", function (e) {
        e.preventDefault();
        openProject(cta.getAttribute("data-project-open"));
      });
    });
  }

  /* ---------- Contact form (static fallback: opens email app) ---------- */
  var form = document.getElementById("contact-form");
  if (form) {
    var status = document.getElementById("form-status");
    var endpoint = "https://script.google.com/macros/s/AKfycbzQXtUUsfOULdkRoy48fmZdU4t_KhAh0d1xmx_K3ACFCsPL7MXCoa69TxtasSh-Bq9p/exec"; // Google Apps Script web app /exec URL
    var fields = {
      name: form.querySelector("#name"),
      email: form.querySelector("#email"),
      message: form.querySelector("#message"),
      consent: form.querySelector("#consent")
    };

    function setError(field, message) {
      var err = form.querySelector('[data-error-for="' + field.id + '"]');
      if (message) {
        field.setAttribute("aria-invalid", "true");
        if (err) { err.textContent = message; err.classList.add("show"); }
      } else {
        field.removeAttribute("aria-invalid");
        if (err) { err.textContent = ""; err.classList.remove("show"); }
      }
    }

    function validate() {
      var valid = true;
      var firstInvalid = null;

      if (!fields.name.value.trim()) {
        setError(fields.name, "Please enter your name.");
        valid = false; firstInvalid = firstInvalid || fields.name;
      } else setError(fields.name, "");

      var email = fields.email.value.trim();
      if (!email) {
        setError(fields.email, "Please enter your email address.");
        valid = false; firstInvalid = firstInvalid || fields.email;
      } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
        setError(fields.email, "Please enter a valid email address.");
        valid = false; firstInvalid = firstInvalid || fields.email;
      } else setError(fields.email, "");

      if (!fields.message.value.trim()) {
        setError(fields.message, "Please add a short message about your workload.");
        valid = false; firstInvalid = firstInvalid || fields.message;
      } else setError(fields.message, "");

      if (!fields.consent.checked) {
        setError(fields.consent, "Please accept the privacy note to continue.");
        valid = false; firstInvalid = firstInvalid || fields.consent;
      } else setError(fields.consent, "");

      if (firstInvalid) firstInvalid.focus();
      return valid;
    }

    [fields.name, fields.email, fields.message].forEach(function (field) {
      if (!field) return;
      field.addEventListener("blur", function () {
        if (field.value.trim() || field.getAttribute("aria-invalid") === "true") {
          if (field === fields.name && !field.value.trim()) setError(field, "Please enter your name.");
          else if (field === fields.email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(field.value.trim())) setError(field, field.value.trim() ? "Please enter a valid email address." : "Please enter your email address.");
          else if (field === fields.message && !field.value.trim()) setError(field, "Please add a short message about your workload.");
          else setError(field, "");
        }
      });
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!validate()) {
        if (status) {
          status.className = "form-status form-status--error show";
          status.textContent = "Please check the highlighted fields and try again.";
        }
        return;
      }

      var name = fields.name.value.trim();
      var email = fields.email.value.trim();
      var company = (form.querySelector("#company") || {}).value || "";
      var timezone = (form.querySelector("#timezone") || {}).value || "";
      var service = (form.querySelector("#service") || {}).value || "";
      var message = fields.message.value.trim();

      var subject = "Portfolio enquiry — " + name;
      var body = "Name: " + name + "\n" +
        "Email: " + email + "\n" +
        (company ? "Company/organisation: " + company + "\n" : "") +
        (timezone ? "Time zone: " + timezone + "\n" : "") +
        (service ? "Service interest: " + service + "\n" : "") +
        "\n" + message + "\n\n" +
        "Sent from the portfolio contact form.";

      if (endpoint) {
        var submitButton = form.querySelector('button[type="submit"]');
        if (submitButton) submitButton.disabled = true;

        fetch(endpoint, {
          method: "POST",
          headers: { "Content-Type": "text/plain;charset=utf-8", "Accept": "application/json" },
          body: JSON.stringify({
            name: name,
            email: email,
            company: company,
            timezone: timezone,
            service: service,
            message: message,
            consent: fields.consent.checked,
            page: window.location.href
          })
        })
          .then(function (res) {
            return res.text().then(function (text) {
              var data = null;
              try { data = JSON.parse(text); } catch (err) { data = null; }
              if (!res.ok) throw new Error("HTTP " + res.status);
              if (!data || data.ok !== true) throw new Error(data && data.error || "Unexpected response");
            });
          })
          .then(function () {
            form.reset();
            if (status) {
              status.className = "form-status form-status--success show";
              status.textContent = "Thank you — your message has been received and saved. I’ll reply as soon as I can.";
            }
          })
          .catch(function () {
            if (status) {
              status.className = "form-status form-status--error show";
              status.textContent = "Something went wrong. Please email ronel.flamengco.va@gmail.com directly.";
            }
          })
          .finally(function () {
            if (submitButton) submitButton.disabled = false;
          });
      } else {
        window.location.href = "mailto:ronel.flamengco.va@gmail.com?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
        if (status) {
          status.className = "form-status form-status--success show";
          status.textContent = "Opening your email app with your message ready. If it doesn’t open, email ronel.flamengco.va@gmail.com directly.";
        }
      }
    });
  }

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });
})();
