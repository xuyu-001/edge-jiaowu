(() => {
  if (location.origin !== "https://jiaowu.juwp.edu.cn" || location.pathname !== "/sso.jsp") {
    return;
  }

  const navigation = performance.getEntriesByType("navigation")[0];
  const status = navigation?.responseStatus;
  // Some versions of Edge do not expose the navigation status. In that case
  // recognize the heading used by the school's Tomcat error page.
  const heading = document.querySelector("h1")?.textContent.trim() ?? "";
  const is404 = status ? status === 404 : /^HTTP\s*(?:状态|Status)\s*404\b/i.test(heading);
  if (!is404) return;

  // Drop the failed callback's query before replacing the history entry.
  history.replaceState(null, "", "/sso.jsp");
  location.replace("http://jiaowu.juwp.edu.cn:8080/jsxsd/framework/xsMainV.htmlx");
})();
