const topNav = document.querySelector(".top-navbar");
const navbar = document.querySelector(".navbar");
const navbarLinks = document.querySelectorAll(".text-teal");

let lastState = false;

window.addEventListener("scroll", () => {
  const isScrolled = window.scrollY > 70;
  const isMoveUp = window.scrollY > 280;


  if (isScrolled !== lastState) {
    lastState = isScrolled;

    topNav.classList.toggle("top-op-bg", isScrolled);
    navbar.classList.toggle("nav-op-bg", isScrolled);

    navbarLinks.forEach((link) => {
      link.classList.toggle("text-white", isScrolled);
      link.classList.toggle("text-teal", !isScrolled);
    });
  }


  topNav.classList.toggle("move-up", isMoveUp);
});