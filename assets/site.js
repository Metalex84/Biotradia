const siteHeader = document.querySelector(".site-header");

if (siteHeader) {
  const updateHeaderHeight = () => {
    document.documentElement.style.setProperty(
      "--site-header-height",
      `${Math.ceil(siteHeader.getBoundingClientRect().height)}px`
    );
  };

  updateHeaderHeight();

  if ("ResizeObserver" in window) {
    const headerObserver = new ResizeObserver(updateHeaderHeight);
    headerObserver.observe(siteHeader);
  } else {
    window.addEventListener("resize", updateHeaderHeight);
  }
}

document.querySelectorAll("button.beware").forEach(b=>b.addEventListener("click",()=>{const h=document.getElementById("humor");h.hidden=!h.hidden;b.setAttribute("aria-expanded",String(!h.hidden));if(!h.hidden)h.scrollIntoView({block:"start"});}));
