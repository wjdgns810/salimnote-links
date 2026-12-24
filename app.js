/* 살림살이 노트 링크 허브 — 카테고리 필터 · 검색 · 상품명 복사 */
(function () {
  "use strict";

  var grid = document.getElementById("grid");
  var cards = Array.prototype.slice.call(grid.querySelectorAll(".card"));
  var filters = Array.prototype.slice.call(document.querySelectorAll(".filter"));
  var search = document.getElementById("search");
  var empty = document.getElementById("empty");
  var viewTitle = document.getElementById("view-title");
  var viewNote = document.getElementById("view-note");
  var toast = document.getElementById("toast");

  var VIEWS = {
    all: { title: "전체 상품", note: "최신 회차부터" },
    kimchi: { title: "김치·반찬", note: "김치·젓갈·반찬을 최신 회차부터" },
    bulk: { title: "대용량 비교", note: "100g·100ml당 단가를 함께 비교" },
    kitchen: { title: "주방용품", note: "실사용 비교 · 새 회차가 올라오면 계속 추가" }
  };

  var state = { filter: "all", query: "" };

  function epNumber(card) {
    return parseInt(card.getAttribute("data-ep"), 10) || 0;
  }

  function normalize(s) {
    return (s || "").toLowerCase().replace(/\s+/g, " ").trim();
  }

  function apply(updateHash) {
    var view = VIEWS[state.filter] || VIEWS.all;
    var q = normalize(state.query);
    var shown = 0;

    cards.forEach(function (card) {
      var cats = (card.getAttribute("data-cats") || "").split(/\s+/);
      var inView = state.filter === "all" || cats.indexOf(state.filter) !== -1;
      var text = normalize(card.textContent);
      var hit = !q || text.indexOf(q) !== -1;
      var show = inView && hit;
      card.hidden = !show;
      if (show) shown += 1;
    });

    // Newest episode first within every view.
    cards.slice().sort(function (a, b) { return epNumber(b) - epNumber(a); })
      .forEach(function (card) { grid.appendChild(card); });

    viewTitle.textContent = view.title;
    viewNote.textContent = view.note + (q ? " · 검색 '" + state.query.trim() + "'" : "") + " · " + shown + "개";
    empty.hidden = shown !== 0;

    filters.forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-filter") === state.filter ? "true" : "false");
    });

    if (updateHash && history.replaceState) {
      var hash = state.filter === "all" ? "" : "#" + state.filter;
      history.replaceState(null, "", location.pathname + location.search + hash);
    }
  }

  filters.forEach(function (btn) {
    btn.addEventListener("click", function () {
      state.filter = btn.getAttribute("data-filter") || "all";
      apply(true);
    });
  });

  search.addEventListener("input", function () {
    state.query = search.value || "";
    apply(false);
  });

  // Hero shortcut chips
  Array.prototype.slice.call(document.querySelectorAll("[data-jump]")).forEach(function (a) {
    a.addEventListener("click", function (e) {
      var target = a.getAttribute("data-jump");
      if (!VIEWS[target]) return;
      e.preventDefault();
      state.filter = target;
      apply(true);
      var head = document.querySelector(".section-head");
      if (head && head.scrollIntoView) head.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });

  // Copy product name
  var toastTimer = null;
  function showToast(msg) {
    toast.textContent = msg;
    toast.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove("show"); }, 1700);
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      try {
        var ta = document.createElement("textarea");
        ta.value = text;
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        document.execCommand("copy");
        document.body.removeChild(ta);
        resolve();
      } catch (err) { reject(err); }
    });
  }

  Array.prototype.slice.call(document.querySelectorAll(".copy")).forEach(function (btn) {
    btn.addEventListener("click", function () {
      var target = document.getElementById(btn.getAttribute("data-copy"));
      if (!target) return;
      var text = (target.textContent || "").trim();
      copyText(text).then(function () {
        btn.classList.add("done");
        btn.querySelector(".copy-text").textContent = "복사됨";
        showToast("상품명을 복사했어요");
        setTimeout(function () {
          btn.classList.remove("done");
          btn.querySelector(".copy-text").textContent = "복사";
        }, 1600);
      }).catch(function () {
        showToast("복사가 안 되면 상품명을 길게 눌러 복사해 주세요");
      });
    });
  });

  // Initial state from URL hash (#kimchi / #bulk / #kitchen)
  var initial = (location.hash || "").replace("#", "");
  if (VIEWS[initial]) state.filter = initial;
  apply(false);
})();
