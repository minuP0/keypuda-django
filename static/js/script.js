/* =========================================================
   KeyPuda - script.js (Django 버전)
   1) 모바일 네비 토글
   2) 키보드 찾기 3단계 추천 + 추천 모델 상세 페이지로 연결
   3) 문의 폼: Django 서버로 실제 제출 (픽셀 이벤트만 발생)
========================================================= */

// ---------- 0. 문의 제출 후 복귀 ----------
// 문의를 보내면 서버가 주소에 #contact 를 붙여 메인으로 돌려보낸다.
// 이때 맨 위에서부터 폼까지 훑고 내려오는 애니메이션 없이, 곧바로 문의 폼으로 이동시킨다.
if (window.location.hash === "#contact") {
  const root = document.documentElement;
  const saved = root.style.scrollBehavior;
  root.style.scrollBehavior = "auto";
  const jump = () => {
    const target = document.getElementById("contact");
    if (target) target.scrollIntoView();
  };
  jump();
  window.addEventListener("load", () => {
    jump();
    root.style.scrollBehavior = saved;
  });
}

// ---------- 1. 모바일 네비 ----------
const navToggle = document.getElementById("navToggle");
const navLinks = document.getElementById("navLinks");

if (navToggle && navLinks) {
  navToggle.addEventListener("click", () => navLinks.classList.toggle("is-open"));
  navLinks.querySelectorAll("a").forEach((a) =>
    a.addEventListener("click", () => navLinks.classList.remove("is-open"))
  );
}

// ---------- 2. 키보드 찾기 추천 ----------
const answers = { use: null, noise: null, feel: null };

// 추천 모델. slug 는 Django 상세 페이지 주소(/product/<slug>/)와 연결된다.
const MODELS = {
  one: {
    name: "KeyPuda One",
    slug: "keypuda-one",
    desc: "처음 자석축을 만나는 분께 딱. 게임과 업무 어디에 써도 균형 잡힌, 제가 직접 쓰는 입문 모델이에요.",
  },
  pro: {
    name: "KeyPuda Pro",
    slug: "keypuda-pro",
    desc: "빠른 반응에 진심인 분께. 가벼운 키압과 즉각적인 입력에 초점을 맞춰 개발 중인 게이밍 시제품이에요.",
  },
  silent: {
    name: "KeyPuda Silent",
    slug: "keypuda-silent",
    desc: "조용한 환경이 중요한 분께. 묵직하고 안정적인 키감에 소음을 줄인, 개발 중인 업무용 시제품이에요.",
  },
};

function recommend() {
  if (!answers.use || !answers.noise || !answers.feel) return;

  let model = "one";
  if (answers.noise === "quiet" || answers.feel === "heavy") model = "silent";
  if (answers.use === "game" && answers.feel === "light") model = "pro";

  const data = MODELS[model];
  document.getElementById("resultName").textContent = data.name;
  document.getElementById("resultDesc").textContent = data.desc;

  // 추천된 모델의 상세 페이지로 버튼 링크를 바꿔준다.
  const link = document.getElementById("resultLink");
  if (link) link.href = "/product/" + data.slug + "/";

  const box = document.getElementById("finderResult");
  box.hidden = false;
  box.scrollIntoView({ behavior: "smooth", block: "center" });

  if (window.fbq) window.fbq("track", "Lead", { model: data.name });
}

document.querySelectorAll("#finderTool .chip").forEach((chip) => {
  chip.addEventListener("click", () => {
    answers[chip.dataset.key] = chip.dataset.val;
    chip.parentElement.querySelectorAll(".chip").forEach((c) => c.classList.remove("is-active"));
    chip.classList.add("is-active");
    recommend();
  });
});

// ---------- 3. 문의 폼 ----------
const form = document.getElementById("contactForm");
if (form) {
  form.addEventListener("submit", () => {
    if (window.fbq) window.fbq("track", "Contact");
  });
}
